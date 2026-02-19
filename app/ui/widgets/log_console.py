"""Scrollable text widget for log output."""

import tkinter as tk
from tkinter import ttk


class LogConsole:
    """Custom scrollable text widget for displaying logs."""

    def __init__(self, parent, height: int = 15, width: int = 80):
        """Initialize log console.
        
        Args:
            parent: Parent widget
            height: Number of rows
            width: Number of columns
        """
        self.frame = ttk.Frame(parent)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Text widget with hacker theme
        self.text = tk.Text(
            self.frame,
            height=height,
            width=width,
            yscrollcommand=scrollbar.set,
            state=tk.DISABLED,
            bg="#050810",
            fg="#00ff41",
            font=("Courier New", 10),
            insertbackground="#00ff41"
        )
        self.text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text.yview)

    def write(self, message: str):
        """Write message to console.
        
        Args:
            message: Message to write
        """
        self.text.config(state=tk.NORMAL)
        self.text.insert(tk.END, message)
        self.text.see(tk.END)
        self.text.config(state=tk.DISABLED)

    def clear(self):
        """Clear console contents."""
        self.text.config(state=tk.NORMAL)
        self.text.delete(1.0, tk.END)
        self.text.config(state=tk.DISABLED)

    def pack(self, **kwargs):
        """Pack the widget."""
        self.frame.pack(**kwargs)
