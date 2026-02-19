"""Table widget for displaying results."""

import tkinter as tk
from tkinter import ttk
from typing import List


class ResultsTable:
    """Custom Treeview table for displaying results."""

    def __init__(self, parent, columns: List[str], height: int = 15):
        """Initialize results table.
        
        Args:
            parent: Parent widget
            columns: List of column names
            height: Number of visible rows
        """
        self.columns = columns
        self.tree = ttk.Treeview(parent, columns=columns, height=height, show='headings')
        
        # Configure style for Treeview
        style = ttk.Style()
        style.configure("Treeview",
                       background="#050810",
                       foreground="#00ff41",
                       fieldbackground="#050810",
                       font=("Courier New", 10))
        style.configure("Treeview.Heading",
                       background="#0a0e27",
                       foreground="#00d4ff",
                       font=("Courier New", 10, "bold"))
        style.map('Treeview', background=[('selected', '#00ff41')], foreground=[('selected', '#050810')])
        
        # Configure columns
        for col in columns:
            self.tree.column(col, width=150, anchor=tk.W)
            self.tree.heading(col, text=col)

    def add_row(self, *values):
        """Add row to table.
        
        Args:
            values: Values for each column
        """
        if len(values) != len(self.columns):
            raise ValueError(f"Expected {len(self.columns)} values, got {len(values)}")
        self.tree.insert("", tk.END, values=values)

    def clear(self):
        """Clear all rows."""
        for item in self.tree.get_children():
            self.tree.delete(item)

    def pack(self, **kwargs):
        """Pack the widget."""
        self.tree.pack(**kwargs)
