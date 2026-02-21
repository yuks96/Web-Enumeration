"""Web server fingerprinting and technology detection."""

from typing import Dict, List, Set


class Fingerprinter:
    """Analyzes HTTP headers and content for technology identification."""

    # Common header patterns for technology detection
    TECH_PATTERNS = {
        'Server': {
            'Apache': ['Apache'],
            'Nginx': ['nginx'],
            'Microsoft-IIS': ['Microsoft-IIS', 'IIS'],
            'Cloudflare': ['cloudflare'],
        },
        'X-Powered-By': {
            'PHP': ['PHP'],
            'ASP.NET': ['ASP.NET'],
            'Express': ['Express'],
        },
        'X-AspNet-Version': {
            'ASP.NET': ['.*'],
        },
        'X-Frame-Options': {
            'Security-Header': ['.*'],
        },
    }

    @staticmethod
    def fingerprint_headers(headers: Dict[str, str]) -> Dict[str, Set[str]]:
        """Identify technologies from HTTP headers.
        
        Args:
            headers: HTTP response headers
            
        Returns:
            Dictionary of detected technologies by category
        """
        detected = {}

        for header_name, patterns in Fingerprinter.TECH_PATTERNS.items():
            if header_name in headers:
                header_value = headers[header_name]
                for tech, indicators in patterns.items():
                    for indicator in indicators:
                        if indicator == '.*' or indicator.lower() in header_value.lower():
                            if header_name not in detected:
                                detected[header_name] = set()
                            # Prefer returning the matched indicator in lowercase
                            if indicator == '.*':
                                detected[header_name].add(tech.lower())
                            else:
                                detected[header_name].add(indicator.lower())

        return detected

    @staticmethod
    def extract_cookies(headers: Dict[str, str]) -> Dict[str, str]:
        """Extract and parse Set-Cookie headers."""
        cookies = {}
        if 'Set-Cookie' in headers:
            cookie_header = headers['Set-Cookie']
            # Simple parsing - split by semicolon and extract name=value
            parts = cookie_header.split(';')[0].strip()
            if '=' in parts:
                name, value = parts.split('=', 1)
                cookies[name] = value
        return cookies

    @staticmethod
    def check_security_headers(headers: Dict[str, str]) -> Dict[str, bool]:
        """Check for presence of security-related headers."""
        security_headers = [
            'Strict-Transport-Security',
            'X-Content-Type-Options',
            'X-Frame-Options',
            'Content-Security-Policy',
            'X-XSS-Protection',
        ]
        
        return {
            header: header in headers
            for header in security_headers
        }
