"""Test fixtures for unit tests."""

import pytest
from unittest.mock import Mock, MagicMock
import requests


@pytest.fixture
def mock_session():
    """Provide a mock requests session."""
    session = Mock(spec=requests.Session)
    return session


@pytest.fixture
def mock_response():
    """Provide a mock HTTP response."""
    response = Mock(spec=requests.Response)
    response.status_code = 200
    response.headers = {
        'Server': 'nginx',
        'Content-Type': 'text/html',
    }
    response.text = '<html><body>Test</body></html>'
    response.content = b'<html><body>Test</body></html>'
    return response


@pytest.fixture
def sample_html():
    """Provide sample HTML content."""
    return """
    <html>
    <head><title>Test Page</title></head>
    <body>
        <a href="/internal">Internal Link</a>
        <a href="https://external.com">External Link</a>
        <a href="/another">Another Link</a>
    </body>
    </html>
    """


@pytest.fixture
def sample_robots():
    """Provide sample robots.txt content."""
    return """
    User-agent: *
    Disallow: /admin
    Disallow: /private
    Allow: /admin/public
    
    User-agent: Googlebot
    Disallow: /secret
    """


@pytest.fixture
def sample_sitemap():
    """Provide sample sitemap.xml content."""
    return """
    <?xml version="1.0" encoding="UTF-8"?>
    <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
        <url>
            <loc>https://example.com/page1</loc>
        </url>
        <url>
            <loc>https://example.com/page2</loc>
        </url>
    </urlset>
    """
