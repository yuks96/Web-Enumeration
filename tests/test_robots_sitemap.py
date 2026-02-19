"""Unit tests for robots.txt and sitemap parsing."""

import pytest
from app.core.robots_sitemap import RobotsSitemapParser


class TestRobotsSitemapParser:
    """Tests for robots.txt and sitemap parsing."""

    def test_parse_robots_txt(self, sample_robots):
        """Test robots.txt parsing."""
        rules = RobotsSitemapParser.parse_robots_txt(sample_robots)
        
        assert '*' in rules
        assert 'Googlebot' in rules
        assert '/admin' in rules['*']['disallow']

    def test_parse_sitemap_xml(self, sample_sitemap):
        """Test sitemap.xml parsing."""
        urls = RobotsSitemapParser.parse_sitemap_xml(sample_sitemap)
        
        assert len(urls) == 2
        assert any("page1" in url for url in urls)

    def test_extract_paths_from_robots(self, sample_robots):
        """Test path extraction from robots.txt."""
        paths = RobotsSitemapParser.extract_paths_from_robots(sample_robots)
        
        assert len(paths) > 0
        assert '/admin' in paths


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
