"""HTML report generation and export."""

from pathlib import Path
from typing import Optional


class HTMLReporter:
    """Generates professional HTML reports from scan results."""

    TEMPLATE_DIR = Path(__file__).parent / 'templates'

    @staticmethod
    def load_template() -> str:
        """Load HTML report template.
        
        Returns:
            Template content as string
        """
        template_path = HTMLReporter.TEMPLATE_DIR / 'report_template.html'
        try:
            with open(template_path, 'r') as f:
                return f.read()
        except FileNotFoundError:
            return HTMLReporter.get_default_template()

    @staticmethod
    def get_default_template() -> str:
        """Get default template if file not found."""
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>WebEnum Report - {target}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1 { color: #333; }
        table { border-collapse: collapse; width: 100%; margin: 20px 0; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #4CAF50; color: white; }
        .section { margin: 20px 0; }
    </style>
</head>
<body>
    <h1>Web Enumeration Report</h1>
    <div class="section">
        <h2>Target: {target}</h2>
        <p>Scan Date: {timestamp}</p>
    </div>
    {content}
</body>
</html>
"""

    @staticmethod
    def generate_report(scan_result) -> str:
        """Generate HTML report from scan results.
        
        Args:
            scan_result: ScanResult object
            
        Returns:
            HTML content as string
        """
        template = HTMLReporter.load_template()
        
        # Build content sections
        sections = []
        
        if scan_result.ip_addresses:
            sections.append(HTMLReporter._build_section(
                'DNS Information',
                scan_result.ip_addresses
            ))
        
        if scan_result.technologies:
            sections.append(HTMLReporter._build_section(
                'Detected Technologies',
                scan_result.technologies
            ))
        
        if scan_result.found_directories:
            sections.append(HTMLReporter._build_section(
                'Found Directories',
                scan_result.found_directories
            ))

        content = '\n'.join(sections)
        
        # Escape template braces (CSS uses braces) then re-insert placeholders
        safe = template.replace('{', '{{').replace('}', '}}')
        for key in ('target', 'timestamp', 'duration', 'content'):
            safe = safe.replace(f'{{{{{key}}}}}', f'{{{key}}}')

        duration = getattr(scan_result, 'scan_duration', 0.0)

        return safe.format(
            target=scan_result.target_url,
            timestamp=scan_result.timestamp.isoformat(),
            duration=duration,
            content=content
        )

    @staticmethod
    def _build_section(title: str, data) -> str:
        """Build an HTML section."""
        return f"<div class='section'><h2>{title}</h2><p>{data}</p></div>"

    @staticmethod
    def save_report(scan_result, output_path: str) -> bool:
        """Save HTML report to file.
        
        Args:
            scan_result: ScanResult object
            output_path: Path to save HTML file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            html_content = HTMLReporter.generate_report(scan_result)
            
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'w') as f:
                f.write(html_content)
            
            return True
        except Exception as e:
            print(f"Error saving HTML report: {e}")
            return False
