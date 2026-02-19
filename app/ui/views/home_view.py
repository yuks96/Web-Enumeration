"""Home view for URL input and scan options."""

import tkinter as tk
from tkinter import ttk, messagebox
from app.models import ScanTarget
from app.utils.validators import URLValidator


class HomeView:
    """Home tab with URL input and scan configuration."""

    def __init__(self, parent):
        """Initialize home view.
        
        Args:
            parent: Parent widget (notebook)
        """
        self.frame = ttk.Frame(parent)
        parent.add(self.frame, text="Home")
        
        # Hacker theme colors
        self.bg_dark = "#0a0e27"
        self.accent_neon = "#00ff41"
        self.accent_cyan = "#00d4ff"
        self.text_light = "#e0e0e0"
        
        self.scan_callback = None
        self._create_widgets()

    def _create_widgets(self):
        """Create view widgets."""
        # Title with hacker style
        title_frame = tk.Frame(self.frame, bg=self.bg_dark)
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text=">>> WebEnum Enumeration Scanner <<<",
            font=("Courier New", 18, "bold"),
            bg=self.bg_dark,
            fg=self.accent_neon
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="═" * 50,
            font=("Courier New", 10),
            bg=self.bg_dark,
            fg=self.accent_cyan
        )
        subtitle_label.pack()
        
        # URL input frame
        url_frame = ttk.LabelFrame(self.frame, text="[→] Target URL", padding=15)
        url_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.url_entry = ttk.Entry(url_frame, width=60)
        self.url_entry.pack(fill=tk.X, pady=5)
        self.url_entry.insert(0, "https://example.com")
        
        # Options frame
        options_frame = ttk.LabelFrame(self.frame, text="[→] Scan Options", padding=15)
        options_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.dns_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options_frame,
            text="◆ DNS Lookup",
            variable=self.dns_var
        ).pack(anchor=tk.W, pady=5)
        
        self.finger_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options_frame,
            text="◆ Fingerprinting",
            variable=self.finger_var
        ).pack(anchor=tk.W, pady=5)
        
        self.robots_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options_frame,
            text="◆ Parse robots.txt & sitemap",
            variable=self.robots_var
        ).pack(anchor=tk.W, pady=5)
        
        self.crawl_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options_frame,
            text="◆ Crawl Internal Links",
            variable=self.crawl_var
        ).pack(anchor=tk.W, pady=5)
        
        self.dir_enum_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options_frame,
            text="◆ Directory Enumeration",
            variable=self.dir_enum_var
        ).pack(anchor=tk.W, pady=5)
        
        self.sub_enum_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            options_frame,
            text="◆ Subdomain Enumeration (slow)",
            variable=self.sub_enum_var
        ).pack(anchor=tk.W, pady=5)
        
        # Start button
        button_frame = tk.Frame(self.frame, bg=self.bg_dark)
        button_frame.pack(pady=20)
        
        self.start_button = ttk.Button(
            button_frame,
            text="[▶] INITIATE SCAN",
            command=self.on_start_scan
        )
        self.start_button.pack(side=tk.LEFT, padx=5)

    def on_start_scan(self):
        """Handle scan start button."""
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
        
        # Validate URL
        normalized_url = URLValidator.normalize(url)
        if not URLValidator.is_valid(normalized_url):
            messagebox.showerror("Error", f"Invalid URL: {url}")
            return
        
        # Call scan callback if set
        if self.scan_callback:
            self.scan_callback()

    def set_scan_callback(self, callback):
        """Set callback for scan button.
        
        Args:
            callback: Function to call on scan start
        """
        self.scan_callback = callback

    def get_scan_target(self) -> ScanTarget:
        """Get ScanTarget from form.
        
        Returns:
            ScanTarget object
        """
        url = URLValidator.normalize(self.url_entry.get().strip())
        return ScanTarget(
            url=url,
            dns_enabled=self.dns_var.get(),
            crawl_enabled=self.crawl_var.get(),
            dir_enum_enabled=self.dir_enum_var.get(),
            robots_parsing_enabled=self.robots_var.get(),
            fingerprinting_enabled=self.finger_var.get(),
            subdomain_enum_enabled=self.sub_enum_var.get(),
        )

    def disable_controls(self):
        """Disable scan controls during scan."""
        self.url_entry.config(state=tk.DISABLED)
        self.start_button.config(state=tk.DISABLED)

    def enable_controls(self):
        """Enable scan controls after scan."""
        self.url_entry.config(state=tk.NORMAL)
        self.start_button.config(state=tk.NORMAL)
