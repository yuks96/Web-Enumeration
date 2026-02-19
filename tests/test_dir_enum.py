"""Unit tests for directory enumeration."""

import pytest
from app.core.dir_enum import DirectoryEnumerator


class TestDirectoryEnumerator:
    """Tests for directory enumeration."""

    def test_initialization(self):
        """Test enumerator initialization."""
        enum = DirectoryEnumerator()
        assert len(enum.wordlist) > 0

    def test_generate_paths(self):
        """Test path generation."""
        words = ["admin", "api"]
        paths = DirectoryEnumerator.generate_paths("https://example.com", words)
        
        assert len(paths) > 0
        assert any("admin" in path for path in paths)

    def test_wordlist_loading(self):
        """Test wordlist loading."""
        words = DirectoryEnumerator._load_wordlist(None)
        assert len(words) > 0
        assert "admin" in words


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
