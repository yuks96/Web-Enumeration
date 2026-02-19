"""Progress view showing scan progress and live logs."""

import tkinter as tk
from tkinter import ttk
from app.ui.widgets.log_console import LogConsole


class ProgressView:
    """Progress tab showing scan status and logs."""

    def __init__(self, parent):
        """Initialize progress view.
        
        Args:
            parent: Parent widget (notebook)
        """
        self.frame = ttk.Frame(parent)
        parent.add(self.frame, text="Progress")
        
        # Hacker theme colors
        self.bg_dark = "#0a0e27"
        self.accent_neon = "#00ff41"
        self.accent_cyan = "#00d4ff"
        
        self._create_widgets()

    def _create_widgets(self):
        """Create view widgets."""
        # Progress bar
        progress_frame = ttk.LabelFrame(self.frame, text="[▼] Scan Progress", padding=15)
        progress_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.progress = ttk.Progressbar(
            progress_frame,
            length=400,
            mode='determinate',
            maximum=100
        )
        self.progress.pack(fill=tk.X, pady=5)
        
        self.status_label = ttk.Label(progress_frame, text="Status: Ready", font=("Courier New", 10))
        self.status_label.pack(anchor=tk.W)
        
        # Log console
        log_frame = ttk.LabelFrame(self.frame, text="[▼] Scan Log", padding=15)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Use LogConsole widget
        self.log_console = LogConsole(log_frame, height=20, width=100)
        self.log_console.pack(fill=tk.BOTH, expand=True)

    def update_progress(self, value: float, status: str = ""):
        """Update progress bar.
        
        Args:
            value: Progress value (0-100)
            status: Status message
        """
        self.progress['value'] = min(value, 100)
        if status:
            self.status_label.config(text=status)
        self.frame.update_idletasks()

    def add_log(self, message: str):
        """Add message to log console.
        
        Args:
            message: Log message to add
        """
        self.log_console.write(message + "\n")

    def clear_log(self):
        """Clear log console."""
        self.log_console.clear()

    def reset_progress(self):
        """Reset progress bar."""
        self.progress['value'] = 0
        self.status_label.config(text="Ready")
        self.clear_log()
