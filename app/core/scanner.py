"""Main scanner orchestrator that coordinates all enumeration steps."""

import time
from typing import Callable, Optional
from datetime import datetime

from app.models import ScanResult, ScanTarget, ScanStatus
from app.core.http_client import HTTPClient
from app.core.dns_lookup import DNSLookup
from app.core.fingerprint import Fingerprinter
from app.core.crawler import Crawler
from app.core.dir_enum import DirectoryEnumerator
from app.core.robots_sitemap import RobotsSitemapParser
from app.core.subdomain_enum import SubdomainEnumerator
from app.utils.validators import URLValidator


class Scanner:
    """Orchestrates the complete web enumeration scan."""

    def __init__(self, target: ScanTarget, progress_callback: Optional[Callable] = None):
        """Initialize scanner with target.
        
        Args:
            target: ScanTarget object
            progress_callback: Optional callback for progress updates
        """
        # Accept either a ScanTarget or a plain URL string for convenience in tests
        from app.models import ScanTarget as _ScanTarget

        if isinstance(target, str):
            self.target = _ScanTarget(url=target)
        else:
            self.target = target

        self.result = ScanResult(target_url=self.target.url)
        # Expose a convenience `target_url` attribute used by tests
        self.target_url = self.target.url
        self.progress_callback = progress_callback
        self.http_client = HTTPClient()
        self.cancelled = False

    def _progress(self, step: str, percentage: Optional[int] = None):
        """Report progress to callback.
        
        Args:
            step: Current step description
            percentage: Progress percentage (0-100)
        """
        if self.progress_callback:
            self.progress_callback(step, percentage)

    def scan(self) -> ScanResult:
        """Execute complete scan workflow.
        
        Returns:
            ScanResult object with all findings
        """
        start_time = time.time()
        self.result.status = ScanStatus.RUNNING
        
        try:
            base_domain = URLValidator.extract_domain(self.target.url)
            if not base_domain:
                raise ValueError(f"Could not extract domain from {self.target.url}")

            # Step 1: DNS Lookup
            if self.target.dns_enabled and not self.cancelled:
                self._progress("Performing DNS lookup...", 10)
                self._perform_dns_lookup(base_domain)

            # Step 2: HTTP Fingerprinting
            if self.target.fingerprinting_enabled and not self.cancelled:
                self._progress("Fingerprinting web server...", 20)
                self._perform_fingerprinting()

            # Step 3: robots.txt and sitemap
            if self.target.robots_parsing_enabled and not self.cancelled:
                self._progress("Parsing robots.txt and sitemap.xml...", 30)
                self._parse_robots_sitemap()

            # Step 4: Crawling
            if self.target.crawl_enabled and not self.cancelled:
                self._progress("Crawling internal links...", 50)
                self._crawl_links()

            # Step 5: Directory Enumeration
            if self.target.dir_enum_enabled and not self.cancelled:
                self._progress("Enumerating directories...", 70)
                self._enumerate_directories()

            # Step 6: Subdomain Enumeration
            if self.target.subdomain_enum_enabled and not self.cancelled:
                self._progress("Enumerating subdomains...", 85)
                self._enumerate_subdomains(base_domain)

            if not self.cancelled:
                self.result.status = ScanStatus.COMPLETED
                self._progress("Scan completed!", 100)
            else:
                self.result.status = ScanStatus.CANCELLED
                
        except Exception as e:
            self.result.add_error(f"Scan error: {str(e)}")
            self.result.status = ScanStatus.ERROR
            self._progress(f"Error: {str(e)}", 0)

        self.result.scan_duration = time.time() - start_time
        return self.result

    def _perform_dns_lookup(self, domain: str):
        """Perform DNS lookups."""
        try:
            ip = DNSLookup.resolve_hostname(domain)
            if ip:
                self.result.ip_addresses.add(ip)
                
        
            if ip:
                hostname = DNSLookup.reverse_lookup(ip)
                if hostname:
                    self.result.reverse_dns = hostname
        except Exception as e:
            self.result.add_error(f"DNS lookup failed: {str(e)}")

    def _perform_fingerprinting(self):
        """Perform HTTP fingerprinting."""
        try:
            response = self.http_client.get(self.target.url)
            if response:
                self.result.status_code = response.status_code
                self.result.headers = dict(response.headers)
                
                # Fingerprint technologies
                self.result.technologies = Fingerprinter.fingerprint_headers(
                    self.result.headers
                )
                
                # Check security headers
                self.result.security_headers = Fingerprinter.check_security_headers(
                    self.result.headers
                )
                
                # Extract cookies
                self.result.cookies = Fingerprinter.extract_cookies(
                    self.result.headers
                )
        except Exception as e:
            self.result.add_error(f"Fingerprinting failed: {str(e)}")

    def _parse_robots_sitemap(self):
        """Parse robots.txt and sitemap.xml."""
        try:
            # Try to fetch robots.txt
            robots_url = f"{URLValidator.get_base_url(self.target.url)}/robots.txt"
            response = self.http_client.get(robots_url)
            if response and response.status_code == 200:
                self.result.robots_paths = RobotsSitemapParser.extract_paths_from_robots(
                    response.text
                )
            
            # Try to fetch sitemap.xml
            sitemap_url = f"{URLValidator.get_base_url(self.target.url)}/sitemap.xml"
            response = self.http_client.get(sitemap_url)
            if response and response.status_code == 200:
                self.result.sitemap_urls = RobotsSitemapParser.parse_sitemap_xml(
                    response.text
                )
        except Exception as e:
            self.result.add_error(f"robots.txt/sitemap parsing failed: {str(e)}")

    def _crawl_links(self):
        """Crawl internal links."""
        try:
            response = self.http_client.get(self.target.url)
            if response:
                links = Crawler.extract_links(response.text, self.target.url)
                
                # Separate internal and external links
                base_domain = URLValidator.extract_domain(self.target.url)
                if base_domain:
                    self.result.internal_links = Crawler.filter_internal_links(
                        links, base_domain
                    )
                    self.result.external_links = links - self.result.internal_links
        except Exception as e:
            self.result.add_error(f"Crawling failed: {str(e)}")

    def _enumerate_directories(self):
        """Enumerate common directories."""
        try:
            enumerator = DirectoryEnumerator()
            paths = DirectoryEnumerator.generate_paths(
                self.target.url,
                enumerator.wordlist[:50]  # Limit to first 50 for demo
            )
            
            for path in paths:
                if self.cancelled:
                    break
                
                response = self.http_client.head(path)
                if response and 200 <= response.status_code < 300:
                    self.result.found_directories.add(path)
                    self.result.directory_status_codes[path] = response.status_code
        except Exception as e:
            self.result.add_error(f"Directory enumeration failed: {str(e)}")

    def _enumerate_subdomains(self, domain: str):
        """Enumerate common subdomains."""
        try:
            subdomains = SubdomainEnumerator.generate_subdomains(domain)
            
            for subdomain in subdomains:
                if self.cancelled:
                    break
                
                ip = DNSLookup.resolve_hostname(subdomain)
                if ip:
                    self.result.discovered_subdomains.add(subdomain)
        except Exception as e:
            self.result.add_error(f"Subdomain enumeration failed: {str(e)}")

    def cancel(self):
        """Cancel ongoing scan."""
        self.cancelled = True
        self.result.status = ScanStatus.CANCELLED

