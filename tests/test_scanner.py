"""Unit tests for scanner orchestrator."""

import pytest
from app.core.scanner import Scanner, ScanResult


class TestScanner:
    """Tests for scanner functionality."""

    def test_scanner_initialization(self):
        """Test scanner initialization."""
        scanner = Scanner("https://example.com")
        assert scanner.target_url == "https://example.com"
        assert isinstance(scanner.result, ScanResult)

    def test_scan_result_creation(self):
        """Test ScanResult object creation."""
        result = ScanResult(target_url="https://example.com")
        
        assert result.target_url == "https://example.com"
        assert len(result.ip_addresses) == 0
        assert len(result.errors) == 0

    def test_scan_execution(self):
        """Test scan execution."""
        scanner = Scanner("https://example.com")
        result = scanner.scan()
        
        assert result.target_url == "https://example.com"
        assert result.scan_duration >= 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
