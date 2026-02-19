"""Result formatting utilities."""

from typing import Any, Dict, List
import json


class ResultFormatter:
    """Formats enumeration results for display."""

    @staticmethod
    def format_dict(data: Dict[str, Any], indent: int = 0) -> str:
        """Format dictionary for display.
        
        Args:
            data: Dictionary to format
            indent: Indentation level
            
        Returns:
            Formatted string
        """
        lines = []
        prefix = "  " * indent
        
        for key, value in data.items():
            if isinstance(value, dict):
                lines.append(f"{prefix}{key}:")
                lines.append(ResultFormatter.format_dict(value, indent + 1))
            elif isinstance(value, (list, set)):
                lines.append(f"{prefix}{key}:")
                for item in value:
                    lines.append(f"{prefix}  - {item}")
            else:
                lines.append(f"{prefix}{key}: {value}")
        
        return "\n".join(lines)

    @staticmethod
    def format_urls(urls: set, prefix: str = "") -> str:
        """Format URLs for display.
        
        Args:
            urls: Set of URLs
            prefix: Prefix for each line
            
        Returns:
            Formatted string
        """
        return "\n".join([f"{prefix}{url}" for url in sorted(urls)])

    @staticmethod
    def format_headers(headers: Dict[str, str]) -> str:
        """Format HTTP headers.
        
        Args:
            headers: Headers dictionary
            
        Returns:
            Formatted string
        """
        lines = []
        for key, value in sorted(headers.items()):
            lines.append(f"{key}: {value}")
        return "\n".join(lines)

    @staticmethod
    def to_json(data: Any, indent: int = 2) -> str:
        """Convert data to JSON string.
        
        Args:
            data: Data to convert
            indent: JSON indentation
            
        Returns:
            JSON string
        """
        try:
            # Convert sets to lists for JSON serialization
            if isinstance(data, dict):
                data = ResultFormatter._convert_sets_to_lists(data)
            return json.dumps(data, indent=indent, default=str)
        except Exception as e:
            return str(data)

    @staticmethod
    def _convert_sets_to_lists(obj: Any) -> Any:
        """Recursively convert sets to lists."""
        if isinstance(obj, set):
            return list(obj)
        elif isinstance(obj, dict):
            return {k: ResultFormatter._convert_sets_to_lists(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [ResultFormatter._convert_sets_to_lists(item) for item in obj]
        return obj
