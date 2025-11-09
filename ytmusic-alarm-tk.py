#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube Music Alarm System - Tkinter Desktop Application
Replaces the Zenity-based implementation with a comprehensive Tkinter GUI

GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm
License: GPL v3
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
import os
import threading
import time
from datetime import datetime
import getpass
import sys
import subprocess

# System tray imports with fallback
try:
    import pystray
    from PIL import Image, ImageDraw
    SYSTEM_TRAY_SUPPORT = True
except ImportError:
    SYSTEM_TRAY_SUPPORT = False
    print("System tray support disabled: pystray or Pillow not available")
    print("Install with: pip install pystray Pillow")

# Configuration
ALARM_DB = os.path.expanduser("~/.config/hypr/ytmusic_alarms.db")
LOG_FILE = os.path.expanduser("~/.config/hypr/ytmusic_alarm.log")
CACHE_DIR = os.path.expanduser("~/.cache/ytmusic-alarms")
DOWNLOAD_DIR = os.path.expanduser("~/Music/ytmusic-alarms")
DEBUG_MODE = True  # Set to True to enable debug logging

# Unicode fallback configuration
UNICODE_SUPPORT = True  # Set to False to disable Unicode characters

# Font configuration
DEFAULT_FONT_SIZE = 12
MIN_FONT_SIZE = 8
MAX_FONT_SIZE = 16

# Preferred fonts for Unicode support (ordered by preference)
PREFERRED_FONTS = [
    "DejaVu Sans",           # Common on Linux, good Unicode support
    "Noto Sans",             # Google's Unicode font
    "Arial Unicode MS",      # Windows Unicode font
    "Segoe UI Emoji",        # Windows emoji font
    "Symbola",               # Unicode symbol font
    "FreeSans",              # Common free font
    "Liberation Sans",       # Common on Linux
    "Ubuntu",                # Ubuntu default
    "Cantarell",             # GNOME default
    "Arial",                 # Fallback
    "Helvetica",             # Fallback
    "Times New Roman"        # Ultimate fallback
]

# Create directories
os.makedirs(CACHE_DIR, exist_ok=True)
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


class AlarmManager:
    """Core alarm management functionality"""
    
    def __init__(self):
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables"""
        conn = sqlite3.connect(ALARM_DB)
        cursor = conn.cursor()
        
        # Create alarms table if it doesn't exist - match existing schema
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alarms (
                id INTEGER PRIMARY KEY,
                alarm_time TEXT NOT NULL,
                search_query TEXT,
                video_id TEXT,
                title TEXT,
                download_mode INTEGER DEFAULT 0,
                volume INTEGER DEFAULT 80,
                days TEXT DEFAULT 'mon,tue,wed,thu,fri,sat,sun',
                enabled INTEGER DEFAULT 1,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                snooze_until TEXT,
                snooze_duration INTEGER DEFAULT 0,
                is_snoozed INTEGER DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_all_alarms(self):
        """Get all alarms from database"""
        conn = sqlite3.connect(ALARM_DB)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT
                id,
                alarm_time,
                search_query,
                video_id,
                title,
                download_mode,
                volume,
                days,
                enabled,
                created_at,
                snooze_until,
                snooze_duration,
                is_snoozed
            FROM alarms
            ORDER BY alarm_time, id
        ''')
        
        alarms = cursor.fetchall()
        conn.close()
        return alarms
    
    def add_alarm(self, alarm_time, title, search_query, download_mode, volume, days, enabled):
        """Add a new alarm to the database"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO alarms (alarm_time, title, search_query, download_mode, volume, days, enabled)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (alarm_time, title, search_query, download_mode, volume, days, enabled))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error adding alarm: {e}")
            return False
    
    def update_alarm(self, alarm_id, alarm_time, title, search_query, download_mode, volume, days, enabled):
        """Update an existing alarm"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE alarms
                SET alarm_time=?, title=?, search_query=?, download_mode=?, volume=?, days=?, enabled=?
                WHERE id=?
            ''', (alarm_time, title, search_query, download_mode, volume, days, enabled, alarm_id))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating alarm: {e}")
            return False
    
    def delete_alarm(self, alarm_id):
        """Delete an alarm from the database"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM alarms WHERE id=?', (alarm_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting alarm: {e}")
            return False
    
    def toggle_alarm_status(self, alarm_id):
        """Toggle alarm enabled/disabled status"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            # Get current status
            cursor.execute('SELECT enabled FROM alarms WHERE id=?', (alarm_id,))
            result = cursor.fetchone()
            
            if result:
                current_status = result[0]
                new_status = 1 if current_status == 0 else 0
                
                cursor.execute('UPDATE alarms SET enabled=? WHERE id=?', (new_status, alarm_id))
                conn.commit()
                conn.close()
                return new_status
            return None
        except Exception as e:
            print(f"Error toggling alarm status: {e}")
            return None
    
    def get_alarm_details(self, alarm_id):
        """Get detailed information for a specific alarm"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT alarm_time, title, search_query, download_mode, volume, days, enabled, video_id
                FROM alarms WHERE id=?
            ''', (alarm_id,))
            
            result = cursor.fetchone()
            conn.close()
            return result
        except Exception as e:
            print(f"Error getting alarm details: {e}")
            return None
    
    def update_alarm_video_id(self, alarm_id, video_id):
        """Update the video_id for an alarm (stores downloaded filename)"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE alarms SET video_id=? WHERE id=?
            ''', (video_id, alarm_id))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating alarm video_id: {e}")
            return False


class AddAlarmDialog(simpledialog.Dialog):
    """Dialog for adding a new alarm"""
    
    def __init__(self, parent):
        self.result_data = None
        # Get colors from parent application
        self.bg_color = parent.bg_color
        self.fg_color = parent.fg_color
        self.accent_color = parent.accent_color
        self.highlight_color = parent.highlight_color
        super().__init__(parent, title="Add New Alarm")
    
    def body(self, master):
        # Configure dialog window background and master frame
        self.configure(bg=self.bg_color)
        master.configure(bg=self.bg_color)
        
        # Title label
        title_label = tk.Label(master, text="Configure a new music alarm",
                              font=("Arial", 10, "bold"),
                              bg=self.bg_color, fg=self.fg_color)
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Alarm Name
        tk.Label(master, text="Alarm Name:", bg=self.bg_color, fg=self.fg_color).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.name_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.name_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Time (24h format)
        tk.Label(master, text="Time (24h format):", bg=self.bg_color, fg=self.fg_color).grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.time_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.time_entry.grid(row=2, column=1, padx=5, pady=5)
        tk.Label(master, text="Format: HH:MM", font=("Arial", 8), bg=self.bg_color, fg='#aaaaaa').grid(row=3, column=1, sticky="w", padx=5)
        
        # Music Query
        tk.Label(master, text="Music Query:", bg=self.bg_color, fg=self.fg_color).grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.query_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.query_entry.grid(row=4, column=1, padx=5, pady=5)
        
        # Mode
        tk.Label(master, text="Mode:", bg=self.bg_color, fg=self.fg_color).grid(row=5, column=0, sticky="w", padx=5, pady=5)
        self.mode_var = tk.StringVar(value="Stream")
        mode_combo = ttk.Combobox(master, textvariable=self.mode_var, values=["Stream", "Download"], state="readonly", width=27)
        mode_combo.grid(row=5, column=1, padx=5, pady=5)
        
        # Days
        tk.Label(master, text="Days:", bg=self.bg_color, fg=self.fg_color).grid(row=6, column=0, sticky="w", padx=5, pady=5)
        self.days_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.days_entry.grid(row=6, column=1, padx=5, pady=5)
        tk.Label(master, text="mon-fri, weekends, or comma-separated", font=("Arial", 8), bg=self.bg_color, fg='#aaaaaa').grid(row=7, column=1, sticky="w", padx=5)
        
        # Volume
        tk.Label(master, text="Volume (1-100):", bg=self.bg_color, fg=self.fg_color).grid(row=8, column=0, sticky="w", padx=5, pady=5)
        self.volume_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.volume_entry.insert(0, "50")
        self.volume_entry.grid(row=8, column=1, padx=5, pady=5)
        
        # Enabled
        tk.Label(master, text="Enabled:", bg=self.bg_color, fg=self.fg_color).grid(row=9, column=0, sticky="w", padx=5, pady=5)
        self.enabled_var = tk.StringVar(value="Yes")
        enabled_combo = ttk.Combobox(master, textvariable=self.enabled_var, values=["Yes", "No"], state="readonly", width=27)
        enabled_combo.grid(row=9, column=1, padx=5, pady=5)
        
        # Test button
        test_button = ttk.Button(master, text="Test Query", command=self.test_query)
        test_button.grid(row=10, column=1, sticky="e", padx=5, pady=10)
        
        return self.name_entry  # Initial focus
    
    def validate(self):
        """Validate form inputs"""
        name = self.name_entry.get().strip()
        time_str = self.time_entry.get().strip()
        query = self.query_entry.get().strip()
        volume_str = self.volume_entry.get().strip()
        
        # Check required fields
        if not name or not time_str or not query:
            self.dark_messagebox.showerror("Validation Error", "Name, Time, and Music Query are required fields.")
            return False
        
        # Validate time format (HH:MM)
        import re
        time_pattern = re.compile(r'^([0-1][0-9]|2[0-3]):[0-5][0-9]$')
        if not time_pattern.match(time_str):
            self.dark_messagebox.showerror("Validation Error", "Invalid time format. Please use 24-hour format (HH:MM).")
            return False
        
        # Validate volume
        try:
            volume = int(volume_str)
            if volume < 1 or volume > 100:
                raise ValueError
        except ValueError:
            self.dark_messagebox.showerror("Validation Error", "Volume must be a number between 1 and 100.")
            return False
        
        # Default days if empty
        days = self.days_entry.get().strip()
        if not days:
            days = "mon,tue,wed,thu,fri,sat,sun"
        
        # Convert mode to database value
        download_mode = 1 if self.mode_var.get() == "Download" else 0
        
        # Convert enabled to database value
        enabled = 1 if self.enabled_var.get() == "Yes" else 0
        
        self.result_data = {
            'alarm_time': time_str,
            'title': name,
            'search_query': query,
            'download_mode': download_mode,
            'volume': volume,
            'days': days,
            'enabled': enabled
        }
        
        return True
    
    def test_query(self):
        """Test the music query"""
        query = self.query_entry.get().strip()
        if not query:
            self.dark_messagebox.showwarning("Test Query", "Please enter a music query first.")
            return
        
        # Simulate test playback
        self.dark_messagebox.showinfo(
            "Test Query",
            f"Testing music query: '{query}'\n\n"
            f"This would play the music for 30 seconds to test the alarm.\n"
            f"Volume: {self.volume_entry.get()}\n"
            f"Mode: {self.mode_var.get()}"
        )
        
        # Placeholder for actual test playback
        print(f"Test query: {query}")
    
    def buttonbox(self):
        """Override the default buttonbox to apply dark mode styling"""
        box = tk.Frame(self, bg=self.bg_color)
        
        w = ttk.Button(box, text="OK", width=10, command=self.ok, default=tk.ACTIVE)
        w.pack(side=tk.LEFT, padx=5, pady=5)
        w = ttk.Button(box, text="Cancel", width=10, command=self.cancel)
        w.pack(side=tk.LEFT, padx=5, pady=5)

        self.bind("<Return>", self.ok)
        self.bind("<Escape>", self.cancel)

        box.pack()
    
    def apply(self):
        """Store the result data"""
        pass  # Data is stored in validate()


class DarkMessageBox:
    """Custom dark mode message box implementation"""
    
    def __init__(self, parent):
        self.parent = parent
        self.bg_color = parent.bg_color
        self.fg_color = parent.fg_color
        self.accent_color = parent.accent_color
        self.highlight_color = parent.highlight_color
    
    def showinfo(self, title, message):
        """Show info message with dark theme"""
        return self._show_dialog(title, message, "info")
    
    def showerror(self, title, message):
        """Show error message with dark theme"""
        return self._show_dialog(title, message, "error")
    
    def showwarning(self, title, message):
        """Show warning message with dark theme"""
        return self._show_dialog(title, message, "warning")
    
    def askyesno(self, title, message):
        """Show yes/no dialog with dark theme"""
        return self._show_dialog(title, message, "yesno")
    
    def askokcancel(self, title, message):
        """Show ok/cancel dialog with dark theme"""
        return self._show_dialog(title, message, "okcancel")
    
    def _show_dialog(self, title, message, dialog_type):
        """Internal method to create dark mode dialog"""
        dialog = tk.Toplevel(self.parent)
        dialog.title(title)
        dialog.configure(bg=self.bg_color)
        dialog.transient(self.parent)
        dialog.grab_set()
        
        # Center the dialog
        dialog.geometry("+%d+%d" % (
            self.parent.winfo_rootx() + 50,
            self.parent.winfo_rooty() + 50
        ))
        
        # Message label
        message_label = tk.Label(dialog, text=message,
                                bg=self.bg_color, fg=self.fg_color,
                                wraplength=400, justify=tk.LEFT,
                                font=(self.parent.selected_font_family, self.parent.font_size))
        message_label.pack(padx=20, pady=20)
        
        # Button frame
        button_frame = tk.Frame(dialog, bg=self.bg_color)
        button_frame.pack(pady=10)
        
        result = tk.BooleanVar()
        
        def set_result(value):
            result.set(value)
            dialog.destroy()
        
        # Create buttons based on dialog type
        if dialog_type == "yesno":
            ttk.Button(button_frame, text="Yes",
                      command=lambda: set_result(True)).pack(side=tk.LEFT, padx=5)
            ttk.Button(button_frame, text="No",
                      command=lambda: set_result(False)).pack(side=tk.LEFT, padx=5)
        elif dialog_type == "okcancel":
            ttk.Button(button_frame, text="OK",
                      command=lambda: set_result(True)).pack(side=tk.LEFT, padx=5)
            ttk.Button(button_frame, text="Cancel",
                      command=lambda: set_result(False)).pack(side=tk.LEFT, padx=5)
        else:
            ttk.Button(button_frame, text="OK",
                      command=dialog.destroy).pack(padx=5)
        
        # Wait for dialog to close
        self.parent.wait_window(dialog)
        
        if dialog_type in ["yesno", "okcancel"]:
            return result.get()
        return None


class EditAlarmDialog(simpledialog.Dialog):
    """Dialog for editing an existing alarm"""
    
    def __init__(self, parent, alarm_id, alarm_manager):
        self.alarm_id = alarm_id
        self.alarm_manager = alarm_manager
        self.result_data = None
        # Get colors from parent application
        self.bg_color = parent.bg_color
        self.fg_color = parent.fg_color
        self.accent_color = parent.accent_color
        self.highlight_color = parent.highlight_color
        super().__init__(parent, title="Edit Alarm")
    
    def body(self, master):
        # Configure dialog window background and master frame
        self.configure(bg=self.bg_color)
        master.configure(bg=self.bg_color)
        
        # Get current alarm data
        alarm_data = self.alarm_manager.get_alarm_details(self.alarm_id)
        if not alarm_data:
            self.dark_messagebox.showerror("Error", "Alarm not found.")
            self.cancel()
            return
        
        (current_time, current_name, current_query, current_mode,
         current_volume, current_days, current_enabled, stored_video_id) = alarm_data
        
        # Title label
        title_label = tk.Label(master, text="Edit alarm configuration",
                              font=("Arial", 10, "bold"),
                              bg=self.bg_color, fg=self.fg_color)
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Alarm Name
        tk.Label(master, text="Alarm Name:", bg=self.bg_color, fg=self.fg_color).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.name_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.name_entry.insert(0, current_name)
        self.name_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Time (24h format)
        tk.Label(master, text="Time (24h format):", bg=self.bg_color, fg=self.fg_color).grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.time_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.time_entry.insert(0, current_time)
        self.time_entry.grid(row=2, column=1, padx=5, pady=5)
        
        # Music Query
        tk.Label(master, text="Music Query:", bg=self.bg_color, fg=self.fg_color).grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.query_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.query_entry.insert(0, current_query)
        self.query_entry.grid(row=3, column=1, padx=5, pady=5)
        
        # Mode
        tk.Label(master, text="Mode:", bg=self.bg_color, fg=self.fg_color).grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.mode_var = tk.StringVar(value="Download" if current_mode == 1 else "Stream")
        mode_combo = ttk.Combobox(master, textvariable=self.mode_var, values=["Stream", "Download"], state="readonly", width=27)
        mode_combo.grid(row=4, column=1, padx=5, pady=5)
        
        # Days
        tk.Label(master, text="Days:", bg=self.bg_color, fg=self.fg_color).grid(row=5, column=0, sticky="w", padx=5, pady=5)
        self.days_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.days_entry.insert(0, current_days)
        self.days_entry.grid(row=5, column=1, padx=5, pady=5)
        
        # Volume
        tk.Label(master, text="Volume (1-100):", bg=self.bg_color, fg=self.fg_color).grid(row=6, column=0, sticky="w", padx=5, pady=5)
        self.volume_entry = tk.Entry(master, width=30, bg=self.highlight_color, fg=self.fg_color, insertbackground=self.fg_color)
        self.volume_entry.insert(0, str(current_volume))
        self.volume_entry.grid(row=6, column=1, padx=5, pady=5)
        
        # Enabled
        tk.Label(master, text="Enabled:", bg=self.bg_color, fg=self.fg_color).grid(row=7, column=0, sticky="w", padx=5, pady=5)
        self.enabled_var = tk.StringVar(value="Yes" if current_enabled == 1 else "No")
        enabled_combo = ttk.Combobox(master, textvariable=self.enabled_var, values=["Yes", "No"], state="readonly", width=27)
        enabled_combo.grid(row=7, column=1, padx=5, pady=5)
        
        # Test button
        test_button = ttk.Button(master, text="Test Query", command=self.test_query)
        test_button.grid(row=8, column=1, sticky="e", padx=5, pady=10)
        
        return self.name_entry  # Initial focus
    
    def validate(self):
        """Validate form inputs"""
        name = self.name_entry.get().strip()
        time_str = self.time_entry.get().strip()
        query = self.query_entry.get().strip()
        volume_str = self.volume_entry.get().strip()
        
        # Check required fields
        if not name or not time_str or not query:
            self.dark_messagebox.showerror("Validation Error", "Name, Time, and Music Query are required fields.")
            return False
        
        # Validate time format (HH:MM)
        import re
        time_pattern = re.compile(r'^([0-1][0-9]|2[0-3]):[0-5][0-9]$')
        if not time_pattern.match(time_str):
            self.dark_messagebox.showerror("Validation Error", "Invalid time format. Please use 24-hour format (HH:MM).")
            return False
        
        # Validate volume
        try:
            volume = int(volume_str)
            if volume < 1 or volume > 100:
                raise ValueError
        except ValueError:
            self.dark_messagebox.showerror("Validation Error", "Volume must be a number between 1 and 100.")
            return False
        
        # Convert mode to database value
        download_mode = 1 if self.mode_var.get() == "Download" else 0
        
        # Convert enabled to database value
        enabled = 1 if self.enabled_var.get() == "Yes" else 0
        
        self.result_data = {
            'alarm_id': self.alarm_id,
            'alarm_time': time_str,
            'title': name,
            'search_query': query,
            'download_mode': download_mode,
            'volume': volume,
            'days': self.days_entry.get().strip(),
            'enabled': enabled
        }
        
        return True
    
    def test_query(self):
        """Test the music query"""
        query = self.query_entry.get().strip()
        if not query:
            self.dark_messagebox.showwarning("Test Query", "Please enter a music query first.")
            return
        
        # Simulate test playback
        self.dark_messagebox.showinfo(
            "Test Query",
            f"Testing music query: '{query}'\n\n"
            f"This would play the music for 30 seconds to test the alarm.\n"
            f"Volume: {self.volume_entry.get()}\n"
            f"Mode: {self.mode_var.get()}"
        )
        
        # Placeholder for actual test playback
        print(f"Test query: {query}")
    
    def buttonbox(self):
        """Override the default buttonbox to apply dark mode styling"""
        box = tk.Frame(self, bg=self.bg_color)
        
        w = ttk.Button(box, text="OK", width=10, command=self.ok, default=tk.ACTIVE)
        w.pack(side=tk.LEFT, padx=5, pady=5)
        w = ttk.Button(box, text="Cancel", width=10, command=self.cancel)
        w.pack(side=tk.LEFT, padx=5, pady=5)

        self.bind("<Return>", self.ok)
        self.bind("<Escape>", self.cancel)

        box.pack()
    
    def apply(self):
        """Store the result data"""
        pass  # Data is stored in validate()


class AlarmApplication(tk.Tk):
    """Main Tkinter application for alarm management with system tray support"""
    
    def __init__(self, start_in_tray=False):
        super().__init__()
        
        self.alarm_manager = AlarmManager()
        self.selected_alarm_id = None
        
        self.title("YouTube Music Alarm System - Desktop Application")
        self.geometry("800x600")  # Reduced from 1000x600 to 800x600
        self.minsize(800, 600)   # Set minimum window size
        
        # Configure dark colors
        self.bg_color = '#1e1e1e'
        self.fg_color = '#ffffff'
        self.accent_color = '#2E86AB'
        self.highlight_color = '#3a3a3a'
        
        # System tray variables
        self.tray_icon = None
        self.is_minimized_to_tray = False
        
        # Configure dark mode theme
        self.configure_dark_mode()
        
        self.configure(bg=self.bg_color)
        
        # Initialize UI
        self.create_widgets()
        self.refresh_alarm_list()
        
        # Initialize dark mode message box
        self.dark_messagebox = DarkMessageBox(self)
        
        # Override window close behavior
        self.protocol("WM_DELETE_WINDOW", self.minimize_to_tray)
        
        # Start status update thread
        self.status_thread = threading.Thread(target=self.update_status_loop, daemon=True)
        self.status_thread.start()
        
        # Initialize system tray if supported
        if SYSTEM_TRAY_SUPPORT:
            self.setup_system_tray()
            
            # Start minimized to tray if requested
            if start_in_tray:
                self.after(100, self.minimize_to_tray)
    
    def configure_dark_mode(self):
        """Configure dark mode colors and styles"""
        # Configure ttk styles for dark mode
        self.style = ttk.Style()
        self.style.theme_use('clam')  # Use clam theme as base for dark mode
        
        # Configure fonts that support Unicode characters
        self.font_size = DEFAULT_FONT_SIZE
        self.selected_font_family = self.detect_best_font()
        self.unicode_font = (self.selected_font_family, self.font_size)  # Font that supports Unicode
        self.button_font = (self.selected_font_family, self.font_size)   # Font for buttons with Unicode
        
        print(f"Using font: {self.selected_font_family} for Unicode support")
        
        # Configure Treeview for dark mode
        self.style.configure("Treeview",
                            background=self.highlight_color,
                            foreground=self.fg_color,
                            fieldbackground=self.highlight_color,
                            borderwidth=0,
                            font=self.unicode_font)
        
        self.style.configure("Treeview.Heading",
                            background=self.bg_color,
                            foreground=self.fg_color,
                            relief="flat",
                            font=self.unicode_font)
        
        self.style.map('Treeview',
                      background=[('selected', self.accent_color)],
                      foreground=[('selected', self.fg_color)])
        
        # Configure other widgets
        self.style.configure("TFrame", background=self.bg_color)
        self.style.configure("TLabel", background=self.bg_color, foreground=self.fg_color, font=self.unicode_font)
        self.style.configure("TButton", background=self.highlight_color, foreground=self.fg_color, font=self.button_font)
        self.style.configure("TLabelframe", background=self.bg_color, foreground=self.fg_color)
        self.style.configure("TLabelframe.Label", background=self.bg_color, foreground=self.fg_color, font=self.unicode_font)
    
    def create_widgets(self):
        """Create all UI widgets"""
        # Main frame
        main_frame = ttk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header section
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Title
        title_label = tk.Label(header_frame, text="YouTube Music Alarm System",
                              font=("Arial", 16, "bold"),
                              bg=self.bg_color, fg=self.fg_color)
        title_label.pack(side=tk.LEFT)
        
        # Status display
        self.status_label = tk.Label(header_frame, text="Loading...", font=("Arial", 10),
                                   bg=self.bg_color, fg='#aaaaaa')
        self.status_label.pack(side=tk.RIGHT)
        
        # User info
        self.user_label = tk.Label(header_frame, text=f"User: {getpass.getuser()}",
                                 font=("Arial", 9), bg=self.bg_color, fg='#aaaaaa')
        self.user_label.pack(side=tk.RIGHT, padx=(0, 20))
        
        # Selected alarm display
        self.selected_label = tk.Label(main_frame, text="Selected Alarm: None",
                                     font=("Arial", 10, "bold"),
                                     bg=self.bg_color, fg=self.accent_color)
        self.selected_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Alarm list section
        list_frame = ttk.LabelFrame(main_frame, text="Alarms - Click to Select (Right-click for menu)", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Create treeview for alarm list
        columns = ("ID", "Time", "Name", "Mode", "Volume", "Days", "Enabled", "Snooze")
        self.alarm_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=12)
        
        # Configure columns
        self.alarm_tree.heading("ID", text="ID")
        self.alarm_tree.heading("Time", text="Time")
        self.alarm_tree.heading("Name", text="Name")
        self.alarm_tree.heading("Mode", text="Mode")
        self.alarm_tree.heading("Volume", text="Volume")
        self.alarm_tree.heading("Days", text="Days")
        self.alarm_tree.heading("Enabled", text="Enabled")
        self.alarm_tree.heading("Snooze", text="Snooze")
        
        # Set column widths
        self.alarm_tree.column("ID", width=40)
        self.alarm_tree.column("Time", width=60)
        self.alarm_tree.column("Name", width=200)
        self.alarm_tree.column("Mode", width=80)
        self.alarm_tree.column("Volume", width=60)
        self.alarm_tree.column("Days", width=120)
        self.alarm_tree.column("Enabled", width=60)
        self.alarm_tree.column("Snooze", width=60)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.alarm_tree.yview)
        self.alarm_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack treeview and scrollbar
        self.alarm_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.alarm_tree.bind('<<TreeviewSelect>>', self.on_alarm_select)
        
        # Bind right-click context menu
        self.alarm_tree.bind('<Button-3>', self.show_context_menu)
        
        # Create context menu with Unicode emojis and fallback - apply dark mode styling
        self.context_menu = tk.Menu(self, tearoff=0,
                                   bg=self.highlight_color,
                                   fg=self.fg_color,
                                   activebackground=self.accent_color,
                                   activeforeground=self.fg_color)
        if UNICODE_SUPPORT:
            self.context_menu.add_command(label="✏️ Edit Alarm", command=self.edit_alarm)
            self.context_menu.add_command(label="🗑️ Delete Alarm", command=self.delete_alarm)
            self.context_menu.add_command(label="🔄 Toggle Status", command=self.toggle_alarm)
            self.context_menu.add_command(label="🎵 Test Playback", command=self.test_alarm)
            self.context_menu.add_separator()
            self.context_menu.add_command(label="⚙️ Font Size +", command=self.increase_font_size)
            self.context_menu.add_command(label="⚙️ Font Size -", command=self.decrease_font_size)
        else:
            self.context_menu.add_command(label="[Edit] Edit Alarm", command=self.edit_alarm)
            self.context_menu.add_command(label="[X] Delete Alarm", command=self.delete_alarm)
            self.context_menu.add_command(label="[Toggle] Toggle Status", command=self.toggle_alarm)
            self.context_menu.add_command(label="[Play] Test Playback", command=self.test_alarm)
            self.context_menu.add_separator()
            self.context_menu.add_command(label="[+] Font Size +", command=self.increase_font_size)
            self.context_menu.add_command(label="[-] Font Size -", command=self.decrease_font_size)
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        # Action buttons with Unicode emojis and fallback
        buttons = [
            ("➕ Add New Alarm", self.add_alarm),
            ("✏️ Edit Selected", self.edit_alarm),
            ("🗑️ Delete Selected", self.delete_alarm),
            ("🔄 Toggle Status", self.toggle_alarm),
            ("🎵 Test Playback", self.test_alarm),
            ("🔄 Refresh", self.refresh_alarm_list),
            ("❌ Exit", self.quit_app)
        ]
        
        # Apply Unicode fallback if needed
        if not UNICODE_SUPPORT:
            buttons = [
                ("[+] Add New Alarm", self.add_alarm),
                ("[Edit] Edit Selected", self.edit_alarm),
                ("[X] Delete Selected", self.delete_alarm),
                ("[Toggle] Toggle Status", self.toggle_alarm),
                ("[Play] Test Playback", self.test_alarm),
                ("[Refresh] Refresh", self.refresh_alarm_list),
                ("[Exit] Exit", self.quit_app)
            ]
        
        for i, (text, command) in enumerate(buttons):
            btn = ttk.Button(button_frame, text=text, command=command)
            btn.pack(side=tk.LEFT, padx=5)
    
    def on_alarm_select(self, event):
        """Handle alarm selection from treeview"""
        selection = self.alarm_tree.selection()
        if selection:
            item = selection[0]
            item_values = self.alarm_tree.item(item, 'values')
            alarm_id = item_values[0]
            self.selected_alarm_id = alarm_id
            
            if DEBUG_MODE:
                print(f"DEBUG: on_alarm_select - item: {item}, values: {item_values}")
                print(f"DEBUG: on_alarm_select - extracted alarm_id: {alarm_id}")
            
            # Update selected alarm display
            alarm_name = self.alarm_tree.item(item, 'values')[2]
            self.selected_label.config(text=f"Selected Alarm: {alarm_name} (ID: {alarm_id})")
    
    def show_context_menu(self, event):
        """Show context menu on right-click"""
        item = self.alarm_tree.identify_row(event.y)
        if item:
            # Select the item that was right-clicked
            self.alarm_tree.selection_set(item)
            self.on_alarm_select(None)
            
            # Show context menu at cursor position
            self.context_menu.post(event.x_root, event.y_root)
    
    def refresh_alarm_list(self):
        """Refresh the alarm list display"""
        # Clear existing items
        for item in self.alarm_tree.get_children():
            self.alarm_tree.delete(item)
        
        # Get alarms from database
        alarms = self.alarm_manager.get_all_alarms()
        
        if DEBUG_MODE:
            print(f"DEBUG: refresh_alarm_list - found {len(alarms)} alarms in database")
        
        if not alarms:
            # Show empty message
            self.alarm_tree.insert("", "end", values=("", "No alarms", "Configure alarms first", "", "", "", "", ""))
            return
        
        # Add alarms to treeview
        for i, alarm in enumerate(alarms):
            (alarm_id, alarm_time, search_query, video_id, title,
             download_mode, volume, days, enabled, created_at,
             snooze_until, snooze_duration, is_snoozed) = alarm
            
            if DEBUG_MODE:
                print(f"DEBUG: refresh_alarm_list - alarm {i}: id={alarm_id}, name='{title}', query='{search_query}'")
            
            # Format display values with Unicode indicators and fallback
            mode_display = "Download" if download_mode == 1 else "Stream"
            if UNICODE_SUPPORT:
                enabled_display = "✅" if enabled == 1 else "❌"
                snooze_display = "⏰" if is_snoozed == 1 else ""
            else:
                enabled_display = "[ON]" if enabled == 1 else "[OFF]"
                snooze_display = "[SNOOZE]" if is_snoozed == 1 else ""
            
            # Truncate long names and days for display
            title_display = title[:40] + "..." if len(title) > 40 else title if title else "Untitled"
            days_display = days[:15] + "..." if len(days) > 15 else days
            
            self.alarm_tree.insert("", "end", values=(
                alarm_id, alarm_time, title_display, mode_display,
                volume, days_display, enabled_display, snooze_display
            ))
    
    def add_alarm(self):
        """Open add alarm dialog"""
        dialog = AddAlarmDialog(self)
        if dialog.result_data:
            success = self.alarm_manager.add_alarm(**dialog.result_data)
            if success:
                self.dark_messagebox.showinfo("Success", f"Alarm '{dialog.result_data['title']}' added successfully!")
                self.refresh_alarm_list()
            else:
                self.dark_messagebox.showerror("Error", "Failed to add alarm to database.")
    
    def edit_alarm(self):
        """Open edit alarm dialog for selected alarm"""
        if not self.selected_alarm_id:
            self.dark_messagebox.showerror("Error", "Please select an alarm first.")
            return
        
        dialog = EditAlarmDialog(self, self.selected_alarm_id, self.alarm_manager)
        if dialog.result_data:
            success = self.alarm_manager.update_alarm(**dialog.result_data)
            if success:
                self.dark_messagebox.showinfo("Success", f"Alarm '{dialog.result_data['title']}' updated successfully!")
                self.refresh_alarm_list()
            else:
                self.dark_messagebox.showerror("Error", "Failed to update alarm in database.")
    
    def delete_alarm(self):
        """Delete selected alarm with confirmation"""
        if not self.selected_alarm_id:
            self.dark_messagebox.showerror("Error", "Please select an alarm first.")
            return
        
        # Get alarm name for confirmation
        alarm_data = self.alarm_manager.get_alarm_details(self.selected_alarm_id)
        if not alarm_data:
            self.dark_messagebox.showerror("Error", "Alarm not found.")
            return
        
        alarm_name = alarm_data[1]
        
        result = self.dark_messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete the alarm '{alarm_name}'?\n\nThis action cannot be undone."
        )
        
        if result:
            success = self.alarm_manager.delete_alarm(self.selected_alarm_id)
            if success:
                self.dark_messagebox.showinfo("Success", f"Alarm '{alarm_name}' deleted successfully!")
                self.selected_alarm_id = None
                self.selected_label.config(text="Selected Alarm: None")
                self.refresh_alarm_list()
            else:
                self.dark_messagebox.showerror("Error", "Failed to delete alarm from database.")
    
    def toggle_alarm(self):
        """Toggle selected alarm status"""
        if not self.selected_alarm_id:
            self.dark_messagebox.showerror("Error", "Please select an alarm first.")
            return
        
        # Get alarm name for status message
        alarm_data = self.alarm_manager.get_alarm_details(self.selected_alarm_id)
        if not alarm_data:
            self.dark_messagebox.showerror("Error", "Alarm not found.")
            return
        
        alarm_name = alarm_data[1]
        
        new_status = self.alarm_manager.toggle_alarm_status(self.selected_alarm_id)
        if new_status is not None:
            status_text = "enabled" if new_status == 1 else "disabled"
            self.dark_messagebox.showinfo("Success", f"Alarm '{alarm_name}' {status_text}!")
            self.refresh_alarm_list()
        else:
            self.dark_messagebox.showerror("Error", "Failed to toggle alarm status.")
    
    def test_alarm(self):
        """Test playback for selected alarm"""
        if DEBUG_MODE:
            print(f"DEBUG: test_alarm called, selected_alarm_id: {self.selected_alarm_id}")
        
        if not self.selected_alarm_id:
            self.dark_messagebox.showerror("Error", "Please select an alarm first.")
            return
        
        # Get alarm details
        alarm_data = self.alarm_manager.get_alarm_details(self.selected_alarm_id)
        if DEBUG_MODE:
            print(f"DEBUG: test_alarm - alarm_data from database: {alarm_data}")
        
        if not alarm_data:
            self.dark_messagebox.showerror("Error", "Alarm not found.")
            return
        
        (alarm_time, alarm_name, music_query, download_mode,
         volume, days, enabled, stored_video_id) = alarm_data
        
        mode_text = "Download" if download_mode == 1 else "Stream"
        
        if DEBUG_MODE:
            print(f"DEBUG: test_alarm - Alarm details - name: {alarm_name}, query: {music_query}, mode: {mode_text}, volume: {volume}")
        
        # Show test info
        self.dark_messagebox.showinfo(
            "Test Playback",
            f"Testing alarm '{alarm_name}'\n\n"
            f"Music query: {music_query}\n"
            f"Volume: {volume}\n"
            f"Mode: {mode_text}\n\n"
            f"Playback will start for 30 seconds..."
        )
        
        # Actual playback functionality
        try:
            import subprocess
            import os
            
            if DEBUG_MODE:
                print(f"DEBUG: Starting playback in {mode_text} mode")
            
            # Build yt-dlp command
            if download_mode == 1:
                # Download mode - download and play
                output_template = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")
                cmd = [
                    "yt-dlp", "-x", "--audio-format", "mp3",
                    "--output", output_template,
                    f"ytsearch1:{music_query}"
                ]
                
                if DEBUG_MODE:
                    print(f"DEBUG: Download command: {' '.join(cmd)}")
                
                # Run download with timeout to avoid blocking UI
                try:
                    # Check if we already have a stored file for this alarm
                    if stored_video_id and os.path.exists(os.path.join(DOWNLOAD_DIR, stored_video_id)):
                        # Use the stored file
                        downloaded_file = os.path.join(DOWNLOAD_DIR, stored_video_id)
                        if DEBUG_MODE:
                            print(f"DEBUG: Using stored file: {downloaded_file}")
                        play_cmd = ["mpv", f"--volume={volume}", "--length=30", downloaded_file]
                        if DEBUG_MODE:
                            print(f"DEBUG: Play command: {' '.join(play_cmd)}")
                        process = subprocess.Popen(play_cmd)
                        if DEBUG_MODE:
                            print(f"DEBUG: MPV process started with PID: {process.pid}")
                    else:
                        # Download new file
                        if DEBUG_MODE:
                            print(f"DEBUG: No stored file found, downloading new file")
                        
                        result = subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=60)
                        if DEBUG_MODE:
                            print(f"DEBUG: Download completed successfully")
                            print(f"DEBUG: Download stdout: {result.stdout}")
                            print(f"DEBUG: Download stderr: {result.stderr}")
                        
                        # Parse the output to find the downloaded filename
                        # yt-dlp outputs the final filename in the download line
                        downloaded_filename = None
                        for line in result.stdout.split('\n'):
                            if '[download] Destination:' in line:
                                downloaded_filename = line.split('[download] Destination:')[1].strip()
                                break
                            elif '[download]' in line and 'has already been downloaded' in line:
                                downloaded_filename = line.split('[download]')[1].split('has already been downloaded')[0].strip()
                                break
                        
                        if downloaded_filename:
                            # Extract just the filename from the full path
                            downloaded_filename = os.path.basename(downloaded_filename)
                            if DEBUG_MODE:
                                print(f"DEBUG: Extracted downloaded filename: {downloaded_filename}")
                            
                            # Store the filename in the database for future use
                            self.alarm_manager.update_alarm_video_id(self.selected_alarm_id, downloaded_filename)
                            if DEBUG_MODE:
                                print(f"DEBUG: Stored filename {downloaded_filename} in database for alarm {self.selected_alarm_id}")
                            
                            downloaded_file = os.path.join(DOWNLOAD_DIR, downloaded_filename)
                            if DEBUG_MODE:
                                print(f"DEBUG: Playing downloaded file: {downloaded_file}")
                            play_cmd = ["mpv", f"--volume={volume}", "--length=30", downloaded_file]
                            if DEBUG_MODE:
                                print(f"DEBUG: Play command: {' '.join(play_cmd)}")
                            process = subprocess.Popen(play_cmd)
                            if DEBUG_MODE:
                                print(f"DEBUG: MPV process started with PID: {process.pid}")
                        else:
                            # Fallback: find the latest file in download directory
                            files = os.listdir(DOWNLOAD_DIR)
                            if files:
                                latest_file = max([os.path.join(DOWNLOAD_DIR, f) for f in files],
                                                key=os.path.getctime)
                                if DEBUG_MODE:
                                    print(f"DEBUG: Could not extract filename, playing latest file: {latest_file}")
                                play_cmd = ["mpv", f"--volume={volume}", "--length=30", latest_file]
                                if DEBUG_MODE:
                                    print(f"DEBUG: Play command: {' '.join(play_cmd)}")
                                process = subprocess.Popen(play_cmd)
                                if DEBUG_MODE:
                                    print(f"DEBUG: MPV process started with PID: {process.pid}")
                            else:
                                if DEBUG_MODE:
                                    print(f"DEBUG: No files found in download directory")
                                raise Exception("No file downloaded")
                        
                except subprocess.TimeoutExpired:
                    if DEBUG_MODE:
                        print(f"DEBUG: Download timed out after 60 seconds")
                    raise Exception("Download timed out")
                except subprocess.CalledProcessError as e:
                    if DEBUG_MODE:
                        print(f"DEBUG: Download failed with error: {e}")
                        print(f"DEBUG: Download stderr: {e.stderr}")
                    raise Exception(f"Download failed: {e.stderr}")
            else:
                # Stream mode - stream directly
                play_cmd = [
                    "mpv", f"--volume={volume}", "--length=30",
                    f"ytsearch1:{music_query}"
                ]
                if DEBUG_MODE:
                    print(f"DEBUG: Stream command: {' '.join(play_cmd)}")
                process = subprocess.Popen(play_cmd)
                if DEBUG_MODE:
                    print(f"DEBUG: MPV process started with PID: {process.pid}")
                
            # Show completion message after delay - reduced to 32 seconds to better match 30s playback
            def show_completion():
                if DEBUG_MODE:
                    print(f"DEBUG: Showing completion message")
                self.dark_messagebox.showinfo(
                    "Test Complete",
                    f"Test playback completed for alarm '{alarm_name}'."
                )
            
            if DEBUG_MODE:
                print(f"DEBUG: Scheduling completion message in 32 seconds")
            self.after(32000, show_completion)  # 32 seconds to account for startup
            
        except Exception as e:
            if DEBUG_MODE:
                print(f"DEBUG: Exception occurred: {str(e)}")
                import traceback
                traceback.print_exc()
            self.dark_messagebox.showerror(
                "Playback Error",
                f"Failed to play music: {str(e)}\n\n"
                f"Please check:\n"
                f"• Internet connection\n"
                f"• yt-dlp installation\n"
                f"• mpv installation\n"
                f"• Music query validity"
            )
    
    def update_status_loop(self):
        """Background thread to update status information"""
        while True:
            try:
                self.update_status()
                time.sleep(5)  # Update every 5 seconds
            except Exception as e:
                print(f"Error in status update: {e}")
                time.sleep(10)  # Wait longer on error
    
    def update_status(self):
        """Update status display with current information"""
        status_parts = []
        
        # Check playback status
        playback_pid_file = os.path.join(CACHE_DIR, "current_playback.pid")
        if os.path.exists(playback_pid_file):
            try:
                with open(playback_pid_file, 'r') as f:
                    pid = f.read().strip()
                # Check if process is running (simplified check)
                if pid and pid.isdigit():
                    if UNICODE_SUPPORT:
                        status_parts.append("🎵 Currently Playing")
                    else:
                        status_parts.append("[PLAYING] Currently Playing")
                else:
                    status_parts.append("No active playback")
            except:
                status_parts.append("No active playback")
        else:
            status_parts.append("No active playback")
        
        # Check snooze status
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM alarms WHERE is_snoozed=1;")
            snooze_count = cursor.fetchone()[0]
            conn.close()
            
            if snooze_count > 0:
                # Get snooze details (simplified)
                if UNICODE_SUPPORT:
                    status_parts.append(f"⏰ Snoozed: {snooze_count} alarm(s)")
                else:
                    status_parts.append(f"[SNOOZE] Snoozed: {snooze_count} alarm(s)")
        except:
            pass  # Ignore snooze status errors
        
        status_text = " | ".join(status_parts) if status_parts else "System Ready"
        
        # Update status label in main thread
        self.after(0, lambda: self.status_label.config(text=status_text))
    
    def increase_font_size(self):
        """Increase font size for better readability"""
        if self.font_size < MAX_FONT_SIZE:
            self.font_size += 1
            self.update_fonts()
            self.dark_messagebox.showinfo("Font Size", f"Font size increased to {self.font_size}")
        else:
            self.dark_messagebox.showinfo("Font Size", f"Maximum font size ({MAX_FONT_SIZE}) reached")
    
    def decrease_font_size(self):
        """Decrease font size"""
        if self.font_size > MIN_FONT_SIZE:
            self.font_size -= 1
            self.update_fonts()
            self.dark_messagebox.showinfo("Font Size", f"Font size decreased to {self.font_size}")
        else:
            self.dark_messagebox.showinfo("Font Size", f"Minimum font size ({MIN_FONT_SIZE}) reached")
    
    def detect_best_font(self):
        """Detect the best available font for Unicode support"""
        import tkinter.font as tkfont
        
        available_fonts = list(tkfont.families())
        
        # Try preferred fonts in order
        for font_family in PREFERRED_FONTS:
            if font_family in available_fonts:
                return font_family
        
        # Fallback to first available font
        if available_fonts:
            return available_fonts[0]
        
        # Ultimate fallback
        return "Arial"
    
    def update_fonts(self):
        """Update all fonts in the application"""
        self.unicode_font = (self.selected_font_family, self.font_size)
        self.button_font = (self.selected_font_family, self.font_size)
        
        # Update ttk styles
        self.style.configure("Treeview", font=self.unicode_font)
        self.style.configure("Treeview.Heading", font=self.unicode_font)
        self.style.configure("TLabel", font=self.unicode_font)
        self.style.configure("TButton", font=self.button_font)
        self.style.configure("TLabelframe.Label", font=self.unicode_font)
        
        # Update regular tk widgets
        self.status_label.config(font=(self.selected_font_family, self.font_size))
        self.user_label.config(font=(self.selected_font_family, self.font_size))
        self.selected_label.config(font=(self.selected_font_family, self.font_size))
        
        # Refresh the display
        self.refresh_alarm_list()
    
    def setup_system_tray(self):
        """Setup system tray icon and menu"""
        try:
            # Create tray icon image
            image = self.create_tray_icon()
            
            # Create tray menu
            menu = (
                pystray.MenuItem("Show Window", self.show_from_tray),
                pystray.MenuItem("---", None, enabled=False),
                pystray.MenuItem("Check Alarms", self.check_alarms_now),
                pystray.MenuItem("Stop Playback", self.stop_playback),
                pystray.MenuItem("---", None, enabled=False),
                pystray.MenuItem("Quit", self.quit_from_tray)
            )
            
            # Create tray icon
            self.tray_icon = pystray.Icon(
                "ytmusic_alarm",
                image,
                "YouTube Music Alarm System",
                menu
            )
            
            # Start tray icon in separate thread
            self.tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
            self.tray_thread.start()
            
        except Exception as e:
            print(f"Error setting up system tray: {e}")
    
    def create_tray_icon(self):
        """Create system tray icon image"""
        try:
            # Create a simple icon with PIL
            width = 64
            height = 64
            image = Image.new('RGB', (width, height), color=self.bg_color)
            dc = ImageDraw.Draw(image)
            
            # Draw alarm clock icon
            center_x, center_y = width // 2, height // 2
            radius = 20
            
            # Draw clock face
            dc.ellipse([center_x - radius, center_y - radius,
                       center_x + radius, center_y + radius],
                      outline=self.accent_color, width=3)
            
            # Draw clock hands
            dc.line([center_x, center_y, center_x, center_y - radius + 5],
                   fill=self.fg_color, width=2)
            dc.line([center_x, center_y, center_x + radius - 8, center_y],
                   fill=self.fg_color, width=2)
            
            # Draw music note
            dc.ellipse([center_x + 15, center_y - 10, center_x + 20, center_y - 5],
                      fill=self.accent_color)
            dc.line([center_x + 17, center_y - 5, center_x + 17, center_y + 10],
                   fill=self.accent_color, width=2)
            
            return image
            
        except Exception as e:
            print(f"Error creating tray icon: {e}")
            # Fallback: create a simple colored square
            image = Image.new('RGB', (64, 64), color=self.accent_color)
            return image
    
    def minimize_to_tray(self):
        """Minimize window to system tray"""
        if SYSTEM_TRAY_SUPPORT and self.tray_icon:
            self.withdraw()  # Hide window
            self.is_minimized_to_tray = True
            self.update_tray_tooltip("YouTube Music Alarm (Minimized)")
        else:
            # Fallback: regular minimize
            self.iconify()
    
    def show_from_tray(self, icon=None, item=None):
        """Show window from system tray"""
        self.deiconify()  # Show window
        self.lift()       # Bring to front
        self.focus_force() # Force focus
        self.is_minimized_to_tray = False
        if SYSTEM_TRAY_SUPPORT and self.tray_icon:
            self.update_tray_tooltip("YouTube Music Alarm System")
    
    def update_tray_tooltip(self, tooltip):
        """Update system tray tooltip"""
        if SYSTEM_TRAY_SUPPORT and self.tray_icon:
            self.tray_icon.title = tooltip
    
    def check_alarms_now(self, icon=None, item=None):
        """Manually check alarms from tray menu"""
        try:
            # Run alarm daemon check
            subprocess.Popen(["python3", "alarm_daemon.py"],
                           stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL)
            self.show_notification("Alarm Check", "Checking for active alarms...")
        except Exception as e:
            print(f"Error checking alarms: {e}")
    
    def stop_playback(self, icon=None, item=None):
        """Stop current music playback from tray menu"""
        try:
            # Stop any running mpv processes
            subprocess.run(["pkill", "mpv"], capture_output=True)
            self.show_notification("Playback Stopped", "Music playback has been stopped")
        except Exception as e:
            print(f"Error stopping playback: {e}")
    
    def show_notification(self, title, message):
        """Show desktop notification"""
        try:
            subprocess.run([
                "notify-send", "-u", "normal", "-i", "audio-volume-high",
                title, message, "-a", "YouTube Music Alarm"
            ], check=True)
        except:
            pass  # Notification not critical
    
    def quit_from_tray(self, icon=None, item=None):
        """Quit application from system tray"""
        self.quit_app()
    
    def quit_app(self):
        """Quit the application"""
        if self.dark_messagebox.askokcancel("Quit", "Are you sure you want to quit?"):
            # Stop system tray if running
            if SYSTEM_TRAY_SUPPORT and self.tray_icon:
                self.tray_icon.stop()
            self.destroy()


def main():
    """Main entry point"""
    app = AlarmApplication()
    app.mainloop()


if __name__ == "__main__":
    main()