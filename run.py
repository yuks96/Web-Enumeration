#!/usr/bin/env python3
"""
WebEnum Quick Start Script
Handles initial setup and launches the application
"""

import sys
import os
import subprocess
from pathlib import Path


def check_dependencies():
    """Check if required packages are installed."""
    required = {
        'requests': 'requests',
        'lxml': 'lxml',
        'dns': 'dnspython',
    }

    missing = []
    for import_name, package_name in required.items():
        try:
            __import__(import_name)
        except ImportError:
            missing.append(package_name)

    return missing


def install_dependencies(packages):
    """Install missing dependencies."""
    print(f"\n[*] Installing missing packages: {', '.join(packages)}")
    try:
        subprocess.check_call([
            sys.executable, '-m', 'pip', 'install', '--quiet'
        ] + packages)
        print("[✓] Dependencies installed successfully\n")
        return True
    except subprocess.CalledProcessError:
        print("[✗] Failed to install dependencies")
        print(f"[*] Install manually with: pip install {' '.join(packages)}")
        return False


def check_python_version():
    """Check Python version."""
    if sys.version_info < (3, 8):
        print(f"[✗] Python 3.8+ required, found {sys.version_info.major}.{sys.version_info.minor}")
        sys.exit(1)


def main():
    """Main startup routine."""
    print("\n" + "="*60)
    print("WebEnum - Web Enumeration Tool")
    print("="*60 + "\n")

    # Check Python version
    print("[*] Checking Python version...")
    check_python_version()
    print(f"[✓] Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}\n")

    # Check dependencies
    print("[*] Checking dependencies...")
    missing = check_dependencies()
    
    if missing:
        print(f"[⚠] Missing packages: {', '.join(missing)}\n")
        
        response = input("Install missing packages now? (y/n): ").lower().strip()
        if response == 'y':
            if not install_dependencies(missing):
                print("[!] Some dependencies could not be installed")
                print("[!] The application may not work correctly")
                response = input("Continue anyway? (y/n): ").lower().strip()
                if response != 'y':
                    sys.exit(1)
        else:
            print("[!] WebEnum requires these packages to run")
            print(f"[*] Install with: pip install {' '.join(missing)}")
            sys.exit(1)
    else:
        print("[✓] All dependencies are installed\n")

    # Launch application
    print("[*] Launching WebEnum...")
    print("="*60 + "\n")
    
    try:
        import main
        # If we got here, just run it
        from app.ui.app_window import AppWindow
        from app.ui.views.home_view import HomeView
        from app.ui.views.progress_view import ProgressView
        from app.ui.views.results_view import ResultsView
        import tkinter as tk
        from app.config import WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE

        # Create root window
        root = tk.Tk()
        root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        root.title(WINDOW_TITLE)
        
        # Initialize app window
        app = AppWindow(root)
        
        # Add views
        home_view = HomeView(app.notebook)
        progress_view = ProgressView(app.notebook)
        results_view = ResultsView(app.notebook)
        
        # Store references
        app.home_view = home_view
        app.progress_view = progress_view
        app.results_view = results_view
        
        # Run application
        app.run()
        
    except Exception as e:
        print(f"[✗] Error launching application: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[*] Application closed by user")
        sys.exit(0)
