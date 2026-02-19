"""WebEnum - Web Enumeration Tool
Main application entry point.
"""

import sys
import tkinter as tk
from app.ui.app_window import AppWindow
from app.ui.views.home_view import HomeView
from app.ui.views.progress_view import ProgressView
from app.ui.views.results_view import ResultsView
from app.config import WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE
from app.core.scanner import Scanner
import threading


def main():
    """Initialize and run the application."""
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
    
    # Store references for access
    app.home_view = home_view
    app.progress_view = progress_view
    app.results_view = results_view

    # Wire scan callback from home view to start scanning
    def start_scan():
        target = app.home_view.get_scan_target()

        # Prepare UI
        app.home_view.disable_controls()
        app.progress_view.reset_progress()
        app.progress_view.add_log(f"Starting scan for {target.url}")

        # Progress callback expected by Scanner is (step, percentage)
        def progress_cb(step, percentage=None):
            try:
                value = percentage if percentage is not None else 0
                # Schedule UI updates on main thread
                app.root.after(0, lambda: app.progress_view.update_progress(value, step))
                app.root.after(0, lambda: app.progress_view.add_log(step))
            except Exception:
                pass

        scanner = Scanner(target, progress_callback=progress_cb)

        def run_scan():
            result = scanner.scan()

            def on_complete():
                # Update final UI and results
                app.progress_view.update_progress(100, "Scan completed")
                app.progress_view.add_log("Scan finished")
                try:
                    if result.headers:
                        app.results_view.display_headers(result.headers)
                    if result.internal_links:
                        app.results_view.display_links(result.internal_links)
                    if result.directory_status_codes:
                        app.results_view.display_directories(result.directory_status_codes)
                except Exception:
                    pass

                app.home_view.enable_controls()

            app.root.after(0, on_complete)

        t = threading.Thread(target=run_scan, daemon=True)
        t.start()

    app.home_view.set_scan_callback(start_scan)
    
    # Run application
    try:
        app.run()
    except KeyboardInterrupt:
        app.quit()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
