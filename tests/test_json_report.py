"""Unit tests for JSON report export."""

import pytest
import json
from pathlib import Path
from app.reporting.json_report import JSONReporter
from app.core.scanner import ScanResult


class TestJSONReporter:
    """Tests for JSON report generation."""

    def test_generate_report(self):
        """Test report generation."""
        result = ScanResult(target_url="https://example.com")
        result.ip_addresses.add("93.184.216.34")
        
        report = JSONReporter.generate_report(result)
        
        assert report['metadata']['target_url'] == "https://example.com"
        assert len(report['dns']['ip_addresses']) == 1

    def test_save_report(self, tmp_path):
        """Test report saving."""
        result = ScanResult(target_url="https://example.com")
        output_path = str(tmp_path / "report.json")
        
        success = JSONReporter.save_report(result, output_path)
        
        assert success
        assert Path(output_path).exists()
        
        with open(output_path) as f:
            data = json.load(f)
            assert data['metadata']['target_url'] == "https://example.com"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
