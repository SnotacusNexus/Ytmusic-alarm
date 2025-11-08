#!/usr/bin/env python3
import sqlite3
import os

ALARM_DB = os.path.expanduser("~/.config/hypr/ytmusic_alarms.db")

def check_alarms():
    try:
        conn = sqlite3.connect(ALARM_DB)
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, title, search_query FROM alarms ORDER BY id')
        alarms = cursor.fetchall()
        
        print(f"Found {len(alarms)} alarms in database:")
        for alarm in alarms:
            print(f"ID: {alarm[0]}, Title: {alarm[1]}, Query: {alarm[2]}")
        
        conn.close()
    except Exception as e:
        print(f"Error checking database: {e}")

if __name__ == "__main__":
    check_alarms()