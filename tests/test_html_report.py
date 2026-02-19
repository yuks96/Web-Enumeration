"""Unit tests for HTML report export."""

import pytest
from pathlib import Path
from app.reporting.html_report import HTMLReporter
from app.core.scanner import ScanResult


class TestHTMLReporter:
    """Tests for HTML report generation."""

    def test_generate_report(self):
        """Test HTML report generation."""
        result = ScanResult(target_url="https://example.com")
        result.ip_addresses.add("93.184.216.34")
        
        html = HTMLReporter.generate_report(result)
        
        assert "https://example.com" in html
        assert "<!DOCTYPE html>" in html

    def test_save_report(self, tmp_path):
        """Test HTML report saving."""
        result = ScanResult(target_url="https://example.com")
        output_path = str(tmp_path / "report.html")
        
        success = HTMLReporter.save_report(result, output_path)
        
        assert success
        assert Path(output_path).exists()

    def test_load_template(self):
        """Test template loading."""
        template = HTMLReporter.load_template()
        assert isinstance(template, str)
        assert len(template) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
