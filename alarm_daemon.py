#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube Music Alarm System - Background Daemon
Runs as a persistent background process for alarm checking and music playback

GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm
License: GPL v3
"""

import sqlite3
import os
import time
import threading
import subprocess
from datetime import datetime, timedelta
import sys
import signal
import logging

# Configuration
ALARM_DB = os.path.expanduser("~/.config/hypr/ytmusic_alarms.db")
LOG_FILE = os.path.expanduser("~/.config/hypr/ytmusic_alarm.log")
CACHE_DIR = os.path.expanduser("~/.cache/ytmusic-alarms")
DOWNLOAD_DIR = os.path.expanduser("~/Music/ytmusic-alarms")
PID_FILE = os.path.join(CACHE_DIR, "alarm_daemon.pid")

# Create directories
os.makedirs(CACHE_DIR, exist_ok=True)
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class AlarmDaemon:
    """Background daemon for continuous alarm checking and music playback"""
    
    def __init__(self):
        self.running = False
        self.check_interval = 30  # Check every 30 seconds
        self.current_playback_pid = None
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            # Create alarms table if it doesn't exist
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
            logger.info("Database initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing database: {e}")
    
    def get_active_alarms(self):
        """Get all active (enabled) alarms from database"""
        try:
            conn = sqlite3.connect(ALARM_DB)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, alarm_time, title, search_query, download_mode, volume, days, is_snoozed, snooze_until
                FROM alarms 
                WHERE enabled = 1
                ORDER BY alarm_time
            ''')
            
            alarms = cursor.fetchall()
            conn.close()
            return alarms
        except Exception as e:
            logger.error(f"Error getting active alarms: {e}")
            return []
    
    def is_alarm_day(self, alarm_days, current_day):
        """Check if current day matches alarm days"""
        if not alarm_days:
            return True
        
        day_mapping = {
            'mon': 0, 'tue': 1, 'wed': 2, 'thu': 3, 'fri': 4, 'sat': 5, 'sun': 6
        }
        
        current_day_num = current_day.weekday()
        
        # Handle ranges like "mon-fri"
        if '-' in alarm_days:
            try:
                start_day, end_day = alarm_days.split('-')
                start_num = day_mapping.get(start_day.strip().lower())
                end_num = day_mapping.get(end_day.strip().lower())
                if start_num is not None and end_num is not None:
                    return start_num <= current_day_num <= end_num
            except:
                pass
        
        # Handle comma-separated days
        days_list = [day.strip().lower() for day in alarm_days.split(',')]
        current_day_name = current_day.strftime('%a').lower()
        
        return current_day_name in days_list or 'everyday' in days_list or 'all' in days_list
    
    def is_snoozed(self, is_snoozed, snooze_until):
        """Check if alarm is currently snoozed"""
        if not is_snoozed:
            return False
        
        if not snooze_until:
            return False
        
        try:
            snooze_time = datetime.strptime(snooze_until, '%Y-%m-%d %H:%M:%S')
            return datetime.now() < snooze_time
        except:
            return False
    
    def should_trigger_alarm(self, alarm_time, days, is_snoozed_flag, snooze_until):
        """Determine if alarm should trigger now"""
        now = datetime.now()
        current_time = now.strftime('%H:%M')
        
        # Check if time matches (within 30 second window)
        if alarm_time != current_time:
            return False
        
        # Check if today is an alarm day
        if not self.is_alarm_day(days, now):
            return False
        
        # Check if alarm is snoozed
        if self.is_snoozed(is_snoozed_flag, snooze_until):
            logger.info(f"Alarm is snoozed until {snooze_until}")
            return False
        
        return True
    
    def play_music(self, alarm_id, search_query, download_mode, volume, title):
        """Play music for the triggered alarm"""
        try:
            logger.info(f"Playing music for alarm '{title}': {search_query}")
            
            # Stop any existing playback
            self.stop_playback()
            
            # Build playback command
            if download_mode == 1:
                # Download mode
                output_template = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")
                cmd = [
                    "yt-dlp", "-x", "--audio-format", "mp3",
                    "--output", output_template,
                    f"ytsearch1:{search_query}"
                ]
                
                try:
                    result = subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=60)
                    
                    # Find downloaded file
                    downloaded_filename = None
                    for line in result.stdout.split('\n'):
                        if '[download] Destination:' in line:
                            downloaded_filename = line.split('[download] Destination:')[1].strip()
                            break
                    
                    if downloaded_filename:
                        play_cmd = ["mpv", f"--volume={volume}", downloaded_filename]
                    else:
                        # Fallback to streaming
                        play_cmd = ["mpv", f"--volume={volume}", f"ytsearch1:{search_query}"]
                except subprocess.TimeoutExpired:
                    logger.error("Download timed out, falling back to streaming")
                    play_cmd = ["mpv", f"--volume={volume}", f"ytsearch1:{search_query}"]
                except subprocess.CalledProcessError as e:
                    logger.error(f"Download failed: {e}, falling back to streaming")
                    play_cmd = ["mpv", f"--volume={volume}", f"ytsearch1:{search_query}"]
            else:
                # Stream mode
                play_cmd = ["mpv", f"--volume={volume}", f"ytsearch1:{search_query}"]
            
            # Start playback in background
            process = subprocess.Popen(play_cmd)
            self.current_playback_pid = process.pid
            
            # Save playback PID to file for status monitoring
            with open(os.path.join(CACHE_DIR, "current_playback.pid"), 'w') as f:
                f.write(str(process.pid))
            
            logger.info(f"Started music playback with PID: {process.pid}")
            
            # Send desktop notification
            self.send_notification(f"⏰ Alarm: {title}", f"Playing: {search_query}")
            
        except Exception as e:
            logger.error(f"Error playing music: {e}")
    
    def stop_playback(self):
        """Stop any currently playing music"""
        if self.current_playback_pid:
            try:
                os.kill(self.current_playback_pid, signal.SIGTERM)
                logger.info(f"Stopped playback with PID: {self.current_playback_pid}")
            except:
                pass  # Process might already be terminated
            finally:
                self.current_playback_pid = None
        
        # Remove PID file
        pid_file = os.path.join(CACHE_DIR, "current_playback.pid")
        if os.path.exists(pid_file):
            os.remove(pid_file)
    
    def send_notification(self, title, message):
        """Send desktop notification"""
        try:
            subprocess.run([
                "notify-send", "-u", "critical", "-i", "audio-volume-high",
                title, message, "-a", "YouTube Music Alarm"
            ], check=True)
        except:
            logger.warning("Could not send desktop notification")
    
    def check_alarms(self):
        """Check all active alarms and trigger if needed"""
        alarms = self.get_active_alarms()
        logger.debug(f"Checking {len(alarms)} active alarms")
        
        for alarm in alarms:
            (alarm_id, alarm_time, title, search_query, download_mode, 
             volume, days, is_snoozed_flag, snooze_until) = alarm
            
            if self.should_trigger_alarm(alarm_time, days, is_snoozed_flag, snooze_until):
                logger.info(f"Triggering alarm: {title} at {alarm_time}")
                self.play_music(alarm_id, search_query, download_mode, volume, title)
    
    def run(self):
        """Main daemon loop"""
        self.running = True
        logger.info("Alarm daemon started")
        
        try:
            while self.running:
                self.check_alarms()
                time.sleep(self.check_interval)
        except KeyboardInterrupt:
            logger.info("Alarm daemon stopped by user")
        except Exception as e:
            logger.error(f"Alarm daemon error: {e}")
        finally:
            self.stop_playback()
            logger.info("Alarm daemon stopped")
    
    def stop(self):
        """Stop the daemon"""
        self.running = False
        self.stop_playback()


def write_pid_file():
    """Write daemon PID to file"""
    try:
        with open(PID_FILE, 'w') as f:
            f.write(str(os.getpid()))
    except Exception as e:
        logger.error(f"Error writing PID file: {e}")


def remove_pid_file():
    """Remove daemon PID file"""
    try:
        if os.path.exists(PID_FILE):
            os.remove(PID_FILE)
    except Exception as e:
        logger.error(f"Error removing PID file: {e}")


def is_daemon_running():
    """Check if daemon is already running"""
    if not os.path.exists(PID_FILE):
        return False
    
    try:
        with open(PID_FILE, 'r') as f:
            pid = int(f.read().strip())
        
        # Check if process exists
        os.kill(pid, 0)
        return True
    except:
        # Process doesn't exist or PID file is invalid
        remove_pid_file()
        return False


def main():
    """Main entry point for daemon"""
    if is_daemon_running():
        print("Alarm daemon is already running")
        return
    
    # Write PID file
    write_pid_file()
    
    # Create and run daemon
    daemon = AlarmDaemon()
    
    def signal_handler(signum, frame):
        logger.info(f"Received signal {signum}, stopping daemon")
        daemon.stop()
    
    # Register signal handlers
    signal.signal(signal.SIGTERM, signal_handler)
    signal.signal(signal.SIGINT, signal_handler)
    
    try:
        daemon.run()
    finally:
        remove_pid_file()


if __name__ == "__main__":
    main()