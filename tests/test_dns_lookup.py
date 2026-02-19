"""Unit tests for DNS lookup functionality."""

import pytest
from unittest.mock import patch
from app.core.dns_lookup import DNSLookup


class TestDNSLookup:
    """Tests for DNS resolution."""

    @patch('socket.gethostbyname')
    def test_resolve_hostname(self, mock_resolve):
        """Test hostname resolution."""
        mock_resolve.return_value = "93.184.216.34"
        
        ip = DNSLookup.resolve_hostname("example.com")
        assert ip == "93.184.216.34"

    @patch('socket.gethostbyname')
    def test_resolve_hostname_failure(self, mock_resolve):
        """Test hostname resolution failure."""
        mock_resolve.side_effect = Exception("DNS Error")
        
        ip = DNSLookup.resolve_hostname("invalid.test")
        assert ip is None

    def test_is_valid_ip(self):
        """Test IP validation."""
        assert DNSLookup.is_valid_ip("192.168.1.1")
        assert not DNSLookup.is_valid_ip("invalid")
        assert not DNSLookup.is_valid_ip("999.999.999.999")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
