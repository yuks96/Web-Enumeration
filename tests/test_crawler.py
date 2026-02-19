"""Unit tests for web crawler."""

import pytest
from app.core.crawler import Crawler


class TestCrawler:
    """Tests for web crawler functionality."""

    def test_extract_links(self, sample_html):
        """Test link extraction from HTML."""
        links = Crawler.extract_links(sample_html, "https://example.com")
        
        assert len(links) > 0
        assert any("internal" in link for link in links)

    def test_filter_internal_links(self):
        """Test filtering of internal links."""
        links = {
            "https://example.com/page1",
            "https://example.com/page2",
            "https://external.com/page",
        }
        
        internal = Crawler.filter_internal_links(links, "example.com")
        assert len(internal) == 2
        assert all("example.com" in link for link in internal)

    def test_is_valid_url(self):
        """Test URL validation."""
        assert Crawler.is_valid_url("https://example.com")
        assert Crawler.is_valid_url("http://example.com/path")
        assert not Crawler.is_valid_url("not a url")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
