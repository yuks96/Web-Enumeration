"""Unit tests for URL validators."""

import pytest
from app.utils.validators import URLValidator


class TestURLValidator:
    """Tests for URL validation and normalization."""

    def test_valid_url(self):
        """Test validation of valid URLs."""
        assert URLValidator.is_valid("https://example.com")
        assert URLValidator.is_valid("http://example.com")
        assert URLValidator.is_valid("https://example.com/path")

    def test_invalid_url(self):
        """Test validation of invalid URLs."""
        assert not URLValidator.is_valid("not a url")
        assert not URLValidator.is_valid("")
        assert not URLValidator.is_valid("example.com")  # missing scheme

    def test_normalize_url(self):
        """Test URL normalization."""
        result = URLValidator.normalize("example.com")
        assert result.startswith("https://")

    def test_extract_domain(self):
        """Test domain extraction."""
        domain = URLValidator.extract_domain("https://www.example.com/path")
        assert domain == "example.com"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
