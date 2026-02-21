"""robots.txt and sitemap.xml parsing and retrieval."""

from typing import Set, Optional
from urllib.parse import urljoin
import xml.etree.ElementTree as ET


class RobotsSitemapParser:
    """Parses robots.txt and sitemap.xml files."""

    @staticmethod
    def parse_robots_txt(content: str) -> dict:
        """Parse robots.txt content.
        
        Args:
            content: Content of robots.txt file
            
        Returns:
            Dictionary with user-agents and disallow rules
        """
        rules = {'*': {'disallow': [], 'allow': []}}
        current_agent = '*'

        for line in content.split('\n'):
            line = line.strip()
            # Skip comments and empty lines
            if not line or line.startswith('#'):
                continue

            if line.lower().startswith('user-agent:'):
                current_agent = line.split(':', 1)[1].strip()
                rules[current_agent] = {'disallow': [], 'allow': []}
            elif line.lower().startswith('disallow:'):
                path = line.split(':', 1)[1].strip()
                rules[current_agent]['disallow'].append(path)
            elif line.lower().startswith('allow:'):
                path = line.split(':', 1)[1].strip()
                rules[current_agent]['allow'].append(path)

        return rules

    @staticmethod
    def parse_sitemap_xml(content: str) -> Set[str]:
        """Parse sitemap.xml and extract URLs.
        
        Args:
            content: XML content of sitemap
            
        Returns:
            Set of URLs found in sitemap
        """
        urls = set()
        
        try:
            root = ET.fromstring(content)
            # Handle namespace
            namespace = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

            # Try with namespace first
            for loc in root.findall('.//ns:loc', namespace):
                if loc.text:
                    urls.add(loc.text)

            # Try without namespace
            if not urls:
                for loc in root.findall('.//loc'):
                    if loc.text:
                        urls.add(loc.text)
        except ET.ParseError:
            # Fallback: simple regex extraction for <loc> tags when XML parsing fails
            import re

            for m in re.findall(r'<loc>(.*?)</loc>', content, flags=re.S | re.I):
                urls.add(m.strip())

        return urls

    @staticmethod
    def extract_paths_from_robots(robots_content: str) -> Set[str]:
        """Extract all paths mentioned in robots.txt."""
        paths = set()
        rules = RobotsSitemapParser.parse_robots_txt(robots_content)

        for agent_rules in rules.values():
            for path in agent_rules['disallow']:
                if path:
                    paths.add(path)
            for path in agent_rules['allow']:
                if path:
                    paths.add(path)

        return paths
