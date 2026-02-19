"""Data models for the application."""

from dataclasses import dataclass, field
from typing import Optional, Set, List, Dict, Any
from datetime import datetime
from enum import Enum


class ScanStatus(Enum):
    """Status of a scan."""
    IDLE = "idle"
    RUNNING = "running"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    ERROR = "error"


@dataclass
class ScanTarget:
    """Represents a scanning target."""
    url: str
    dns_enabled: bool = True
    crawl_enabled: bool = True
    dir_enum_enabled: bool = True
    robots_parsing_enabled: bool = True
    fingerprinting_enabled: bool = True
    subdomain_enum_enabled: bool = False
    
    def __post_init__(self):
        """Validate target URL."""
        from app.utils.validators import URLValidator
        if not URLValidator.is_valid(URLValidator.normalize(self.url)):
            raise ValueError(f"Invalid URL: {self.url}")
        # Normalize the URL
        self.url = URLValidator.normalize(self.url)


@dataclass
class Finding:
    """Represents a single finding from enumeration."""
    category: str  # e.g., "directory", "subdomain", "technology"
    value: str
    details: Dict[str, Any] = field(default_factory=dict)
    severity: str = "info"  # info, low, medium, high
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class ScanResult:
    """Aggregated results from all scanning steps."""
    target_url: str
    timestamp: datetime = field(default_factory=datetime.now)
    status: ScanStatus = field(default=ScanStatus.IDLE)
    
    # DNS results
    ip_addresses: Set[str] = field(default_factory=set)
    reverse_dns: Optional[str] = None
    
    # HTTP headers and fingerprinting
    headers: Dict[str, str] = field(default_factory=dict)
    status_code: Optional[int] = None
    technologies: Dict[str, Set[str]] = field(default_factory=dict)
    security_headers: Dict[str, bool] = field(default_factory=dict)
    cookies: Dict[str, str] = field(default_factory=dict)
    
    # Crawling results
    internal_links: Set[str] = field(default_factory=set)
    external_links: Set[str] = field(default_factory=set)
    
    # robots.txt and sitemap
    robots_paths: Set[str] = field(default_factory=set)
    sitemap_urls: Set[str] = field(default_factory=set)
    
    # Directory enumeration
    found_directories: Set[str] = field(default_factory=set)
    directory_status_codes: Dict[str, int] = field(default_factory=dict)
    
    # Subdomain enumeration
    discovered_subdomains: Set[str] = field(default_factory=set)
    
    # Findings
    findings: List[Finding] = field(default_factory=list)
    
    # Metadata
    scan_duration: float = 0.0
    errors: List[str] = field(default_factory=list)

    def add_error(self, error: str):
        """Add error message."""
        self.errors.append(error)

    def add_finding(self, finding: Finding):
        """Add a finding."""
        self.findings.append(finding)

    def get_summary(self) -> Dict[str, Any]:
        """Get summary of results."""
        return {
            'target': self.target_url,
            'timestamp': self.timestamp.isoformat(),
            'status': self.status.value,
            'ip_count': len(self.ip_addresses),
            'links_count': len(self.internal_links) + len(self.external_links),
            'directories_count': len(self.found_directories),
            'subdomains_count': len(self.discovered_subdomains),
            'technologies_count': sum(len(v) for v in self.technologies.values()),
            'findings_count': len(self.findings),
            'duration': self.scan_duration,
        }
