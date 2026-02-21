"""Web crawler for discovering internal links."""

from typing import Set
from urllib.parse import urljoin, urlparse
import re


class Crawler:
    """Crawls web pages to discover internal links."""

    def __init__(self, max_depth: int = 2):
        """Initialize crawler with maximum depth.
        
        Args:
            max_depth: Maximum crawl depth
        """
        self.max_depth = max_depth

    @staticmethod
    def extract_links(html_content: str, base_url: str) -> Set[str]:
        """Extract all links from HTML content.
        
        Args:
            html_content: HTML page content
            base_url: Base URL for relative link resolution
            
        Returns:
            Set of absolute URLs found on page
        """
        links = set()
        
        try:
            try:
                from lxml import html as lxml_html  # type: ignore
                tree = lxml_html.fromstring(html_content)
                # Extract href attributes from all anchors
                for element in tree.xpath('//a[@href]'):
                    href = element.get('href', '').strip()
                    if href and not href.startswith('#'):
                        absolute_url = urljoin(base_url, href)
                        links.add(absolute_url)
            except Exception:
                # Fallback to regex extraction if lxml is not available
                for m in re.findall(r'href=["\']([^"\']+)["\']', html_content, flags=re.I):
                    href = m.strip()
                    if href and not href.startswith('#'):
                        absolute_url = urljoin(base_url, href)
                        links.add(absolute_url)
        except Exception as e:
            print(f"Error parsing HTML: {e}")

        return links

    @staticmethod
    def filter_internal_links(links: Set[str], base_domain: str) -> Set[str]:
        """Filter links to keep only internal (same domain) links.
        
        Args:
            links: Set of URLs to filter
            base_domain: Base domain to match against
            
        Returns:
            Set of internal URLs only
        """
        internal = set()
        
        for link in links:
            try:
                parsed = urlparse(link)
                domain = parsed.netloc.lower()
                # Remove 'www.' for comparison
                domain_clean = domain.replace('www.', '')
                base_clean = base_domain.replace('www.', '')
                
                if domain_clean == base_clean:
                    internal.add(link)
            except Exception:
                pass

        return internal

    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Check if URL is valid."""
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except Exception:
            return False
