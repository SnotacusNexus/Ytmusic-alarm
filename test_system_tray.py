#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for YouTube Music Alarm System Tray functionality
Tests system tray integration and daemon functionality
"""

import os
import sys
import subprocess
import time
import signal

def test_daemon_management():
    """Test daemon start/stop functionality"""
    print("🧪 Testing Daemon Management...")
    
    # Test daemon start
    print("  Starting daemon...")
    result = subprocess.run(["./ytmusic-alarm.sh", "daemon-start"], capture_output=True, text=True)
    print(f"    Output: {result.stdout.strip()}")
    
    if result.returncode != 0:
        print(f"    ❌ Failed to start daemon: {result.stderr}")
        return False
    
    # Wait a moment
    time.sleep(2)
    
    # Test daemon status
    print("  Checking daemon status...")
    result = subprocess.run(["./ytmusic-alarm.sh", "daemon-status"], capture_output=True, text=True)
    print(f"    Output: {result.stdout.strip()}")
    
    if "running" not in result.stdout.lower():
        print("    ❌ Daemon not running after start")
        return False
    
    # Test daemon stop
    print("  Stopping daemon...")
    result = subprocess.run(["./ytmusic-alarm.sh", "daemon-stop"], capture_output=True, text=True)
    print(f"    Output: {result.stdout.strip()}")
    
    if result.returncode != 0:
        print(f"    ❌ Failed to stop daemon: {result.stderr}")
        return False
    
    print("  ✅ Daemon management test passed")
    return True

def test_system_tray_dependencies():
    """Test if system tray dependencies are available"""
    print("🧪 Testing System Tray Dependencies...")
    
    try:
        import pystray
        from PIL import Image
        print("  ✅ pystray and Pillow available")
        return True
    except ImportError as e:
        print(f"  ❌ Missing dependencies: {e}")
        print("  Install with: pip install pystray Pillow")
        return False

def test_tkinter_application():
    """Test Tkinter application startup"""
    print("🧪 Testing Tkinter Application...")
    
    try:
        # Try to import and create minimal app
        import tkinter as tk
        from tkinter import ttk
        
        # Test basic Tkinter functionality
        root = tk.Tk()
        root.withdraw()  # Hide window
        
        # Test dark mode colors (from actual app)
        bg_color = '#1e1e1e'
        fg_color = '#ffffff'
        accent_color = '#2E86AB'
        
        # Test creating a simple widget
        frame = ttk.Frame(root)
        label = tk.Label(frame, text="Test", bg=bg_color, fg=fg_color)
        
        root.destroy()
        print("  ✅ Tkinter application test passed")
        return True
        
    except Exception as e:
        print(f"  ❌ Tkinter test failed: {e}")
        return False

def test_alarm_database():
    """Test alarm database functionality"""
    print("🧪 Testing Alarm Database...")
    
    try:
        import sqlite3
        import os
        
        db_path = os.path.expanduser("~/.config/hypr/ytmusic_alarms.db")
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        # Test database connection and table creation
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if alarms table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='alarms';")
        table_exists = cursor.fetchone() is not None
        
        if not table_exists:
            # Create table if it doesn't exist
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
            print("  ✅ Database table created")
        else:
            print("  ✅ Database table exists")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"  ❌ Database test failed: {e}")
        return False

def test_system_tray_integration():
    """Test system tray integration functionality"""
    print("🧪 Testing System Tray Integration...")
    
    try:
        # Test if the modified application can be imported
        sys.path.insert(0, '.')
        
        # Import the actual module name
        import ytmusic_alarm_tk
        
        print("  ✅ System tray integration imports work")
        return True
        
    except Exception as e:
        print(f"  ❌ System tray integration test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 YouTube Music Alarm System - System Tray Integration Tests")
    print("=" * 60)
    
    tests_passed = 0
    total_tests = 5
    
    # Run tests
    if test_system_tray_dependencies():
        tests_passed += 1
    
    if test_tkinter_application():
        tests_passed += 1
    
    if test_alarm_database():
        tests_passed += 1
    
    if test_system_tray_integration():
        tests_passed += 1
    
    if test_daemon_management():
        tests_passed += 1
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! System tray integration is ready.")
        print("\nUsage examples:")
        print("  ./ytmusic-alarm.sh tray          # Start in system tray")
        print("  ./ytmusic-alarm.sh daemon-start  # Start background daemon")
        print("  ./ytmusic-alarm.sh daemon-status # Check daemon status")
    else:
        print("⚠️  Some tests failed. Please check the dependencies.")
        print("\nRequired dependencies:")
        print("  pip install pystray Pillow")
        print("  sudo apt install python3-tk")
    
    return tests_passed == total_tests

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)