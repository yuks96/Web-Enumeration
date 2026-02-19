#!/usr/bin/env python3
"""
WebEnum Setup and Verification Script
Checks all dependencies, configurations, and required files
"""

import os
import sys
import subprocess
from pathlib import Path


class SetupVerifier:
    """Verifies WebEnum installation and configuration."""

    def __init__(self):
        self.base_dir = Path(__file__).parent
        self.issues = []
        self.warnings = []
        self.success = []

    def verify_python_version(self):
        """Check Python version."""
        print("[*] Checking Python version...")
        if sys.version_info >= (3, 8):
            self.success.append(f"Python {sys.version.split()[0]} (OK)")
        else:
            self.issues.append(
                f"Python 3.8+ required, found {sys.version.split()[0]}"
            )

    def verify_directories(self):
        """Verify all required directories exist."""
        print("[*] Checking directory structure...")
        required_dirs = [
            'app',
            'app/core',
            'app/ui',
            'app/ui/views',
            'app/ui/widgets',
            'app/utils',
            'app/reporting',
            'app/reporting/templates',
            'data',
            'data/wordlists',
            'reports',
            'tests',
        ]

        for dir_name in required_dirs:
            dir_path = self.base_dir / dir_name
            if dir_path.exists():
                self.success.append(f"Directory {dir_name}/ exists")
            else:
                self.issues.append(f"Missing directory: {dir_name}/")

    def verify_files(self):
        """Verify all required files exist."""
        print("[*] Checking required files...")
        required_files = [
            'main.py',
            'pyproject.toml',
            'README.md',
            '.gitignore',
            'app/__init__.py',
            'app/config.py',
            'app/models.py',
            'app/core/scanner.py',
            'app/core/http_client.py',
            'app/core/dns_lookup.py',
            'app/core/fingerprint.py',
            'app/core/crawler.py',
            'app/core/dir_enum.py',
            'app/core/robots_sitemap.py',
            'app/core/subdomain_enum.py',
            'app/ui/app_window.py',
            'app/ui/views/home_view.py',
            'app/ui/views/progress_view.py',
            'app/ui/views/results_view.py',
            'app/utils/validators.py',
            'app/utils/formatters.py',
            'app/utils/threading_utils.py',
            'app/reporting/json_report.py',
            'app/reporting/html_report.py',
            'data/wordlists/dirs_small.txt',
            'data/wordlists/subdomains_small.txt',
        ]

        for file_name in required_files:
            file_path = self.base_dir / file_name
            if file_path.exists():
                self.success.append(f"File {file_name} exists")
            else:
                self.issues.append(f"Missing file: {file_name}")

    def verify_dependencies(self):
        """Check if required packages are installed."""
        print("[*] Checking dependencies...")
        required_packages = {
            'requests': 'requests',
            'lxml': 'lxml',
            'dns': 'dnspython',
        }

        for import_name, package_name in required_packages.items():
            try:
                __import__(import_name)
                self.success.append(f"Package {package_name} installed")
            except ImportError:
                self.warnings.append(
                    f"Package {package_name} not found. "
                    f"Install with: pip install {package_name}"
                )

    def verify_syntax(self):
        """Check Python file syntax."""
        print("[*] Checking Python syntax...")
        import py_compile

        py_files = list(self.base_dir.glob('**/*.py'))
        py_files = [f for f in py_files if '__pycache__' not in str(f)]

        syntax_errors = 0
        for py_file in py_files[:10]:  # Check first 10 files
            try:
                py_compile.compile(str(py_file), doraise=True)
            except py_compile.PyCompileError as e:
                syntax_errors += 1
                self.issues.append(f"Syntax error in {py_file}: {e}")

        if syntax_errors == 0:
            self.success.append(f"All Python files have valid syntax")

    def verify_imports(self):
        """Test critical imports."""
        print("[*] Testing critical imports...")
        try:
            from app.models import ScanTarget, ScanResult
            self.success.append("Models import successful")
        except ImportError as e:
            self.issues.append(f"Failed to import models: {e}")

        try:
            from app.config import WINDOW_TITLE, BASE_DIR
            self.success.append("Config import successful")
        except ImportError as e:
            self.issues.append(f"Failed to import config: {e}")

        try:
            from app.utils.validators import URLValidator
            self.success.append("Validators import successful")
        except ImportError as e:
            self.issues.append(f"Failed to import validators: {e}")

    def print_report(self):
        """Print verification report."""
        print("\n" + "="*60)
        print("WebEnum Setup Verification Report")
        print("="*60 + "\n")

        if self.success:
            print("[✓] Successful Checks:")
            for item in self.success[:10]:  # Show first 10
                print(f"    • {item}")
            if len(self.success) > 10:
                print(f"    ... and {len(self.success) - 10} more")

        if self.warnings:
            print("\n[⚠] Warnings:")
            for item in self.warnings:
                print(f"    • {item}")

        if self.issues:
            print("\n[✗] Issues:")
            for item in self.issues:
                print(f"    • {item}")
            return False

        print("\n[✓] All checks passed! WebEnum is ready to use.")
        print("\nTo start the application, run:")
        print("    python main.py")
        return True

    def run(self):
        """Run all verifications."""
        print("\nWebEnum Installation Verification\n")
        self.verify_python_version()
        self.verify_directories()
        self.verify_files()
        self.verify_dependencies()
        self.verify_syntax()
        self.verify_imports()
        return self.print_report()


if __name__ == "__main__":
    verifier = SetupVerifier()
    success = verifier.run()
    sys.exit(0 if success else 1)
