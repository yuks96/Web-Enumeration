"""Unit tests for HTTP client."""

import pytest
from unittest.mock import Mock, patch
from app.core.http_client import HTTPClient


class TestHTTPClient:
    """Tests for HTTP client functionality."""

    def test_client_initialization(self):
        """Test HTTP client initialization."""
        client = HTTPClient(timeout=5.0, retries=2)
        assert client.timeout == 5.0
        client.close()

    def test_get_request(self):
        """Test GET request."""
        client = HTTPClient()
        with patch.object(client.session, 'get') as mock_get:
            mock_get.return_value = Mock(status_code=200)
            response = client.get("https://example.com")
            assert response.status_code == 200
            mock_get.assert_called_once()
        client.close()

    def test_head_request(self):
        """Test HEAD request."""
        client = HTTPClient()
        with patch.object(client.session, 'head') as mock_head:
            mock_head.return_value = Mock(status_code=200)
            response = client.head("https://example.com")
            assert response.status_code == 200
            mock_head.assert_called_once()
        client.close()

    def test_context_manager(self):
        """Test context manager usage."""
        with HTTPClient() as client:
            assert client is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
