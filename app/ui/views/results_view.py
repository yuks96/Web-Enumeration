"""Results view displaying scan findings in tabbed format."""

import tkinter as tk
from tkinter import ttk


class ResultsView:
    """Results tab showing detailed scan findings."""

    def __init__(self, parent):
        """Initialize results view.
        
        Args:
            parent: Parent widget (notebook)
        """
        self.frame = ttk.Frame(parent)
        parent.add(self.frame, text="Results")
        
        # Hacker theme colors
        self.bg_dark = "#0a0e27"
        self.accent_cyan = "#00d4ff"
        
        self._create_widgets()

    def _create_widgets(self):
        """Create view widgets."""
        # Results notebook for different categories
        self.results_notebook = ttk.Notebook(self.frame)
        self.results_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Headers tab
        headers_frame = ttk.Frame(self.results_notebook)
        self.results_notebook.add(headers_frame, text="[*] HTTP Headers")
        self.headers_text = tk.Text(
            headers_frame,
            height=15,
            bg="#050810",
            fg="#00ff41",
            font=("Courier New", 10)
        )
        self.headers_text.pack(fill=tk.BOTH, expand=True)
        
        # Crawling tab
        crawl_frame = ttk.Frame(self.results_notebook)
        self.results_notebook.add(crawl_frame, text="[*] Crawled Links")
        self.crawl_tree = ttk.Treeview(crawl_frame, columns=("URL",), height=15)
        self.crawl_tree.pack(fill=tk.BOTH, expand=True)
        
        # Directory enumeration tab
        dir_frame = ttk.Frame(self.results_notebook)
        self.results_notebook.add(dir_frame, text="[*] Found Directories")
        self.dir_tree = ttk.Treeview(dir_frame, columns=("Path", "Status"), height=15)
        self.dir_tree.pack(fill=tk.BOTH, expand=True)
        
        # Subdomains tab
        sub_frame = ttk.Frame(self.results_notebook)
        self.results_notebook.add(sub_frame, text="[*] Subdomains")
        self.sub_text = tk.Text(
            sub_frame,
            height=15,
            bg="#050810",
            fg="#00ff41",
            font=("Courier New", 10)
        )
        self.sub_text.pack(fill=tk.BOTH, expand=True)

    def display_headers(self, headers: dict):
        """Display HTTP headers.
        
        Args:
            headers: Dictionary of HTTP headers
        """
        self.headers_text.delete(1.0, tk.END)
        for key, value in headers.items():
            self.headers_text.insert(tk.END, f"{key}: {value}\n")

    def display_links(self, links: set):
        """Display crawled links.
        
        Args:
            links: Set of discovered links
        """
        for item in self.crawl_tree.get_children():
            self.crawl_tree.delete(item)
        
        for link in sorted(links):
            self.crawl_tree.insert("", tk.END, values=(link,))

    def display_directories(self, directories: dict):
        """Display found directories.
        
        Args:
            directories: Dictionary of path: status_code
        """
        for item in self.dir_tree.get_children():
            self.dir_tree.delete(item)
        
        for path, status in directories.items():
            self.dir_tree.insert("", tk.END, values=(path, status))
