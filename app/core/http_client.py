"""HTTP client wrapper for web enumeration requests."""

from typing import Optional, Dict, Any

# Defer importing external HTTP libraries until runtime to avoid editor
# unresolved-import redlines when the project's interpreter isn't configured.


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

    def _create_session(self, retries: int) -> Any:
        """Create a requests session with retry strategy.

        This performs imports locally so the module can be opened in editors
        that don't have the project's virtualenv active.
        """
        try:
            import importlib
            requests = importlib.import_module('requests')
            adapters_mod = importlib.import_module('requests.adapters')
            http_adapter_cls = getattr(adapters_mod, 'HTTPAdapter')
            retry_mod = importlib.import_module('urllib3.util.retry')
            retry_cls = getattr(retry_mod, 'Retry')
        except Exception as e:
            raise RuntimeError("HTTP dependencies not available: requests and urllib3 are required") from e

        session = requests.Session()
        retry_strategy = retry_cls(
            total=retries,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS"],
        )
        adapter = http_adapter_cls(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        return session

    def get(self, url: str, **kwargs) -> Optional[Any]:
        """Perform GET request with timeout."""
        try:
            kwargs.setdefault('timeout', self.timeout)
            kwargs.setdefault('allow_redirects', True)
            return self.session.get(url, **kwargs)
        except Exception as e:
            print(f"GET request failed for {url}: {e}")
            return None

    def head(self, url: str, **kwargs) -> Optional[Any]:
        """Perform HEAD request with timeout."""
        try:
            kwargs.setdefault('timeout', self.timeout)
            kwargs.setdefault('allow_redirects', True)
            return self.session.head(url, **kwargs)
        except Exception as e:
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
