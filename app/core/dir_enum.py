"""Directory enumeration using wordlist paths."""

from typing import Set, List, Optional
from pathlib import Path


class DirectoryEnumerator:
    """Checks for existence of directory paths via HTTP requests."""

    def __init__(self, wordlist_path: Optional[str] = None):
        """Initialize with optional wordlist path.
        
        Args:
            wordlist_path: Path to wordlist file
        """
        self.wordlist = self._load_wordlist(wordlist_path)

    @staticmethod
    def _load_wordlist(path: Optional[str]) -> List[str]:
        """Load wordlist from file.
        
        Args:
            path: Path to wordlist file
            
        Returns:
            List of words/paths
        """
        if not path or not Path(path).exists():
            # Return default common paths
            return [
                'admin', 'login', 'api', 'config', 'backup',
                'uploads', 'downloads', 'static', 'assets',
                'css', 'js', 'images', 'data', 'database'
            ]

        try:
            with open(path, 'r') as f:
                return [line.strip() for line in f if line.strip()]
        except Exception:
            return []

    @staticmethod
    def generate_paths(base_url: str, words: List[str]) -> Set[str]:
        """Generate potential directory paths.
        
        Args:
            base_url: Base URL
            words: List of words to test
            
        Returns:
            Set of potential paths
        """
        paths = set()
        base = base_url.rstrip('/')

        for word in words:
            # Add directory variations
            paths.add(f"{base}/{word}")
            paths.add(f"{base}/{word}/")
            paths.add(f"{base}/{word}.html")
            paths.add(f"{base}/{word}.php")
            paths.add(f"{base}/{word}.asp")
            paths.add(f"{base}/{word}.aspx")

        return paths
