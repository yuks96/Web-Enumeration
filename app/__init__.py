"""WebEnum Application Package"""

__version__ = "1.0.0"
__author__ = "WebEnum Team"

from app.models import ScanTarget, Finding, ScanResult, ScanStatus

__all__ = [
    'ScanTarget',
    'Finding',
    'ScanResult',
    'ScanStatus',
]
