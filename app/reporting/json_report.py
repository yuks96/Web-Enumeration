"""JSON report export functionality."""

import json
from typing import Dict, Any
from datetime import datetime
from pathlib import Path


class JSONReporter:
    """Exports scan results to JSON format."""

    @staticmethod
    def generate_report(scan_result) -> Dict[str, Any]:
        """Convert ScanResult to JSON-serializable dictionary.
        
        Args:
            scan_result: ScanResult object
            
        Returns:
            Dictionary representation of results
        """
        return {
            'metadata': {
                'target_url': scan_result.target_url,
                'timestamp': scan_result.timestamp.isoformat(),
                'scan_duration': scan_result.scan_duration,
            },
            'dns': {
                'ip_addresses': list(scan_result.ip_addresses),
                'reverse_dns': scan_result.reverse_dns,
            },
            'http': {
                'status_code': scan_result.status_code,
                'headers': scan_result.headers,
            },
            'fingerprinting': {
                'technologies': {
                    k: list(v) for k, v in scan_result.technologies.items()
                },
                'security_headers': scan_result.security_headers,
            },
            'crawling': {
                'internal_links': list(scan_result.internal_links),
                'external_links': list(scan_result.external_links),
            },
            'enumeration': {
                'robots_paths': list(scan_result.robots_paths),
                'sitemap_urls': list(scan_result.sitemap_urls),
                'found_directories': list(scan_result.found_directories),
                'discovered_subdomains': list(scan_result.discovered_subdomains),
            },
            'errors': scan_result.errors,
        }

    @staticmethod
    def save_report(scan_result, output_path: str) -> bool:
        """Save scan results to JSON file.
        
        Args:
            scan_result: ScanResult object
            output_path: Path to save JSON file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            report_data = JSONReporter.generate_report(scan_result)
            
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'w') as f:
                json.dump(report_data, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving JSON report: {e}")
            return False
