"""URL validators and normalizers."""

from typing import Optional
from urllib.parse import urlparse, urljoin
import re


class URLValidator:
    """Validates and normalizes URLs."""

    @staticmethod
    def is_valid(url: str) -> bool:
        """Check if URL is valid.
        
        Args:
            url: URL string to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not url or not isinstance(url, str):
            return False
        
        try:
            result = urlparse(url)
            # Must have both scheme and netloc
            return all([result.scheme, result.netloc])
        except Exception:
            return False

    @staticmethod
    def normalize(url: str) -> str:
        """Normalize URL by adding scheme if missing.
        
        Args:
            url: URL to normalize
            
        Returns:
            Normalized URL
        """
        if not url:
            return ""
        
        url = url.strip()
        
        # If no scheme, add https://
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        return url

    @staticmethod
    def extract_domain(url: str) -> Optional[str]:
        """Extract domain from URL.
        
        Args:
            url: Full URL
            
        Returns:
            Domain name or None
        """
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            # Remove 'www.' prefix if present
            if domain.startswith('www.'):
                domain = domain[4:]
            return domain
        except Exception:
            return None

    @staticmethod
    def extract_base_domain(url: str) -> Optional[str]:
        """Extract base domain (without subdomains).
        
        Args:
            url: Full URL
            
        Returns:
            Base domain or None
        """
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            domain = domain.replace('www.', '')
            
            # Simple approach - split by dots and take last 2 parts for most cases
            parts = domain.split('.')
            if len(parts) >= 2:
                return '.'.join(parts[-2:])
            return domain
        except Exception:
            return None

    @staticmethod
    def get_base_url(url: str) -> Optional[str]:
        """Get base URL (scheme + netloc).
        
        Args:
            url: Full URL
            
        Returns:
            Base URL or None
        """
        try:
            parsed = urlparse(url)
            if parsed.scheme and parsed.netloc:
                return f"{parsed.scheme}://{parsed.netloc}"
            return None
        except Exception:
            return None
