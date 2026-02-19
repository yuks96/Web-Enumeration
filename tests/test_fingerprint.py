"""Unit tests for web fingerprinting."""

import pytest
from app.core.fingerprint import Fingerprinter


class TestFingerprinter:
    """Tests for technology fingerprinting."""

    def test_fingerprint_headers(self):
        """Test header fingerprinting."""
        headers = {
            'Server': 'nginx',
            'X-Powered-By': 'PHP/7.4',
        }
        
        detected = Fingerprinter.fingerprint_headers(headers)
        assert 'Server' in detected
        assert 'nginx' in detected['Server']

    def test_security_headers_check(self):
        """Test security header detection."""
        headers = {
            'Strict-Transport-Security': 'max-age=31536000',
            'X-Content-Type-Options': 'nosniff',
        }
        
        security = Fingerprinter.check_security_headers(headers)
        assert security['Strict-Transport-Security'] is True
        assert security['X-Frame-Options'] is False

    def test_extract_cookies(self):
        """Test cookie extraction."""
        headers = {
            'Set-Cookie': 'sessionid=abc123; Path=/; HttpOnly',
        }
        
        cookies = Fingerprinter.extract_cookies(headers)
        assert 'sessionid' in cookies


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
