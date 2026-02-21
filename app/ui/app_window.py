"""Main application window using Tkinter."""

import tkinter as tk
from tkinter import ttk
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from app.ui.views.home_view import HomeView
    from app.ui.views.progress_view import ProgressView
    from app.ui.views.results_view import ResultsView


class AppWindow:
    """Main application window manager."""

    def __init__(self, root: tk.Tk):
        """Initialize main application window.
        
        Args:
            root: Root tkinter window
        """
        self.root = root
        self.root.title("WebEnum - Web Enumeration Tool")
        self.root.geometry("1200x700")
        
        # Hacker theme colors
        self.bg_dark = "#0a0e27"
        self.bg_darker = "#050810"
        self.accent_neon = "#00ff41"
        self.accent_cyan = "#00d4ff"
        self.text_light = "#e0e0e0"
        self.text_dim = "#a0a0a0"
        self.danger = "#ff3333"
        
        self.root.configure(bg=self.bg_darker)
        
        self._setup_style()
        self._create_widgets()

    def _setup_style(self):
        """Configure application style and theme."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Hacker-themed style configuration
        style.configure("TFrame", background=self.bg_dark)
        style.configure("TNotebook", background=self.bg_dark, borderwidth=0)
        style.configure("TNotebook.Tab", padding=[20, 10], font=("Courier New", 10))
        style.map("TNotebook.Tab",
                  background=[("selected", self.accent_neon), ("active", self.accent_cyan)],
                  foreground=[("selected", self.bg_dark), ("active", self.bg_dark)])
        
        style.configure("TLabel", background=self.bg_dark, foreground=self.text_light, font=("Courier New", 10))
        style.configure("Title.TLabel", background=self.bg_dark, foreground=self.accent_neon, font=("Courier New", 18, "bold"))
        style.configure("TLabelFrame", background=self.bg_dark, foreground=self.accent_cyan, font=("Courier New", 10, "bold"))
        style.configure("TLabelFrame.Label", background=self.bg_dark, foreground=self.accent_cyan)
        
        style.configure("TButton", background=self.bg_dark, foreground=self.text_light, font=("Courier New", 10, "bold"), relief="flat", padding=10)
        style.map("TButton",
                  background=[("active", self.accent_neon), ("pressed", self.accent_cyan)],
                  foreground=[("active", self.bg_dark), ("pressed", self.bg_dark)])
        
        style.configure("Danger.TButton", background=self.danger, foreground=self.text_light)
        style.map("Danger.TButton",
                  background=[("active", "#ff6666")],
                  foreground=[("active", self.text_light)])
        
        style.configure("TCheckbutton", background=self.bg_dark, foreground=self.text_light, font=("Courier New", 10))
        style.map("TCheckbutton",
                  background=[("active", self.bg_dark)],
                  foreground=[("active", self.accent_neon)])
        
        style.configure("TEntry", fieldbackground=self.bg_darker, background=self.bg_dark, foreground=self.accent_neon, font=("Courier New", 10), relief="flat", borderwidth=2)
        style.configure("TProgressbar", background=self.accent_neon, troughcolor=self.bg_darker)

    def _create_widgets(self):
        """Create main window widgets."""
        # Create main notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)

        # Placeholder attributes for views (set by caller)
        self.home_view: Optional["HomeView"] = None
        self.progress_view: Optional["ProgressView"] = None
        self.results_view: Optional["ResultsView"] = None

    def run(self):
        """Start the application."""
        self.root.mainloop()

    def quit(self):
        """Close the application."""
        self.root.quit()
