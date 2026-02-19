"""HTTP client wrapper for web enumeration requests."""

import requests
from typing import Optional, Dict, Any
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class HTTPClient:
    """Manages HTTP requests with retry logic and timeout handling."""

    def __init__(self, timeout: float = 10.0, retries: int = 3):
        """Initialize HTTP client with session configuration.
        
        Args:
            timeout: Request timeout in seconds
            retries: Number of retries on connection failure
        """
        self.timeout = timeout
        self.session = self._create_session(retries)

    def _create_session(self, retries: int) -> requests.Session:
        """Create a requests session with retry strategy."""
        session = requests.Session()
        retry_strategy = Retry(
            total=retries,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS"]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        return session

    def get(self, url: str, **kwargs) -> Optional[requests.Response]:
        """Perform GET request with timeout."""
        try:
            kwargs.setdefault('timeout', self.timeout)
            kwargs.setdefault('allow_redirects', True)
            return self.session.get(url, **kwargs)
        except requests.RequestException as e:
            print(f"GET request failed for {url}: {e}")
            return None

    def head(self, url: str, **kwargs) -> Optional[requests.Response]:
        """Perform HEAD request with timeout."""
        try:
            kwargs.setdefault('timeout', self.timeout)
            kwargs.setdefault('allow_redirects', True)
            return self.session.head(url, **kwargs)
        except requests.RequestException as e:
            print(f"HEAD request failed for {url}: {e}")
            return None

    def close(self):
        """Close the session."""
        self.session.close()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
