# 🚀 Advanced Features & Power User Guide

## 📋 Table of Contents
- [System Requirements](#system-requirements)
- [Custom Keybinds](#custom-keybinds)
- [Script Integration](#script-integration)
- [Database Management](#database-management)
- [Custom Themes](#custom-themes)
- [API Usage](#api-usage)
- [System Integration](#system-integration)

## 🐍 System Requirements

### Python 3.13.7+ Required

**For full Unicode emoji support in the Tkinter GUI, Python 3.13.7 or newer is required.**

- **Why 3.13.7?** - Critical Unicode improvements in Tkinter for proper emoji rendering
- **Older versions** may display squares or broken characters instead of emojis
- **Check version**: `python3 --version`
- **Installation**: See [Python 3.13.7 Installation](../README.md#python-3137-installation)

### Unicode Font Support

```bash
# Install Unicode fonts for proper emoji display
sudo apt install fonts-noto-color-emoji

# Verify Unicode support
python3 -c "import tkinter; print('Tkinter Unicode support: ✓')"
```

## ⌨️ Custom Keybinds

### Hyprland Advanced Keybinds

Add to `~/.config/hypr/hyprland.conf`:

```ini
# YouTube Music Alarm - Advanced Keybinds

# Quick alarm management
bind = SUPER, A, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh tk
bind = SUPER, S, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10
bind = SUPER, D, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh cancel-snooze
bind = SUPER, Q, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop

# Quick alarm testing
bind = SUPER, 1, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh test-latest
bind = SUPER, 2, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh search "lo-fi"

# Volume control during playback
bind = , XF86AudioRaiseVolume, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh volume-up
bind = , XF86AudioLowerVolume, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh volume-down
bind = , XF86AudioMute, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh volume-mute

# Status monitoring
bind = SUPER, F12, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh status
bind = SUPER, F11, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh gui-status
```

### i3wm Keybinds

Add to `~/.config/i3/config`:

```ini
# YouTube Music Alarm for i3wm
bindsym $mod+a exec --no-startup-id ~/git/ytmusic-alarm/ytmusic-alarm.sh tk
bindsym $mod+s exec --no-startup-id ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10
bindsym $mod+d exec --no-startup-id ~/git/ytmusic-alarm/ytmusic-alarm.sh cancel-snooze
bindsym $mod+q exec --no-startup-id ~/git/ytmusic-alarm/ytmusic-alarm.sh stop
```

### Sway Keybinds

Add to `~/.config/sway/config`:

```ini
# YouTube Music Alarm for Sway
bindsym $mod+a exec ~/git/ytmusic-alarm/ytmusic-alarm.sh tk
bindsym $mod+s exec ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10
bindsym $mod+d exec ~/git/ytmusic-alarm/ytmusic-alarm.sh cancel-snooze
bindsym $mod+q exec ~/git/ytmusic-alarm/ytmusic-alarm.sh stop
```

## 🔗 Script Integration

### Bash Script Examples

#### Quick Alarm Creator
```bash
#!/bin/bash
# quick-alarm.sh - Create alarms quickly

ALARM_SCRIPT="$HOME/git/ytmusic-alarm/ytmusic-alarm.sh"

case "$1" in
    "morning")
        "$ALARM_SCRIPT" add 07:30 "morning energy" 0 mon-fri 80
        ;;
    "workout")
        "$ALARM_SCRIPT" add 06:00 "workout music" 0 mon,wed,fri 90
        ;;
    "weekend")
        "$ALARM_SCRIPT" add 09:00 "weekend chill" 1 sat,sun 60
        ;;
    "study")
        "$ALARM_SCRIPT" add 20:00 "study focus" 0 mon-sun 40
        ;;
    *)
        echo "Usage: $0 {morning|workout|weekend|study}"
        ;;
esac
```

#### Alarm Backup Script
```bash
#!/bin/bash
# backup-alarms.sh - Backup and restore alarms

ALARM_DB="$HOME/.config/hypr/ytmusic_alarms.db"
BACKUP_DIR="$HOME/.config/hypr/alarm-backups"

mkdir -p "$BACKUP_DIR"

case "$1" in
    "backup")
        timestamp=$(date +%Y%m%d_%H%M%S)
        cp "$ALARM_DB" "$BACKUP_DIR/ytmusic_alarms_${timestamp}.db"
        echo "Backup created: $BACKUP_DIR/ytmusic_alarms_${timestamp}.db"
        ;;
    "restore")
        latest_backup=$(ls -t "$BACKUP_DIR/ytmusic_alarms_"*.db 2>/dev/null | head -1)
        if [[ -n "$latest_backup" ]]; then
            cp "$latest_backup" "$ALARM_DB"
            echo "Restored from: $latest_backup"
        else
            echo "No backups found"
        fi
        ;;
    "list")
        ls -la "$BACKUP_DIR/"*.db 2>/dev/null || echo "No backups"
        ;;
    *)
        echo "Usage: $0 {backup|restore|list}"
        ;;
esac
```

#### System Status Monitor
```bash
#!/bin/bash
# alarm-status.sh - Monitor alarm system status

ALARM_SCRIPT="$HOME/git/ytmusic-alarm/ytmusic-alarm.sh"

while true; do
    clear
    echo "=== YouTube Music Alarm Status ==="
    echo "Time: $(date)"
    echo ""
    
    # Check daemon status
    if pgrep -f "ytmusic-alarm.*daemon" >/dev/null; then
        echo "✓ Daemon: RUNNING"
    else
        echo "✗ Daemon: STOPPED"
    fi
    
    # Check active playback
    if [[ -f "$HOME/.cache/ytmusic-alarms/current_playback.pid" ]]; then
        pid=$(cat "$HOME/.cache/ytmusic-alarms/current_playback.pid")
        if ps -p "$pid" >/dev/null 2>&1; then
            echo "✓ Playback: ACTIVE (PID: $pid)"
        else
            echo "✗ Playback: STOPPED"
        fi
    else
        echo "○ Playback: INACTIVE"
    fi
    
    # Check snooze status
    snooze_count=$(sqlite3 "$HOME/.config/hypr/ytmusic_alarms.db" "SELECT COUNT(*) FROM alarms WHERE is_snoozed=1;" 2>/dev/null || echo "0")
    if [[ "$snooze_count" -gt 0 ]]; then
        echo "⏰ Snooze: ACTIVE ($snooze_count alarms)"
    else
        echo "○ Snooze: INACTIVE"
    fi
    
    # Next alarm
    next_alarm=$(sqlite3 "$HOME/.config/hypr/ytmusic_alarms.db" "SELECT name, time FROM alarms WHERE enabled=1 ORDER BY time LIMIT 1;" 2>/dev/null)
    if [[ -n "$next_alarm" ]]; then
        echo "⏰ Next Alarm: $next_alarm"
    else
        echo "○ Next Alarm: NONE"
    fi
    
    sleep 5
done
```

## 🗄️ Database Management

### Direct SQL Access

#### View All Alarms
```bash
sqlite3 ~/.config/hypr/ytmusic_alarms.db "
SELECT 
    id,
    name,
    time,
    music_query,
    mode,
    days,
    volume,
    enabled,
    is_snoozed,
    snooze_until
FROM alarms
ORDER BY time;
"
```

#### Export Alarms to CSV
```bash
sqlite3 -header -csv ~/.config/hypr/ytmusic_alarms.db "
SELECT 
    name as 'Alarm Name',
    time as 'Time',
    music_query as 'Music',
    CASE mode WHEN 0 THEN 'Stream' ELSE 'Download' END as 'Mode',
    days as 'Days',
    volume as 'Volume',
    CASE enabled WHEN 1 THEN 'Yes' ELSE 'No' END as 'Enabled'
FROM alarms
ORDER BY time;
" > alarms_export.csv
```

#### Import Alarms from CSV
```bash
# Create import script
cat > import_alarms.sql << 'EOF'
.mode csv
.import alarms_import.csv temp_alarms

INSERT OR REPLACE INTO alarms (name, time, music_query, mode, days, volume, enabled)
SELECT 
    "Alarm Name",
    "Time", 
    "Music",
    CASE "Mode" WHEN 'Stream' THEN 0 ELSE 1 END,
    "Days",
    "Volume",
    CASE "Enabled" WHEN 'Yes' THEN 1 ELSE 0 END
FROM temp_alarms;

DROP TABLE temp_alarms;
EOF

sqlite3 ~/.config/hypr/ytmusic_alarms.db < import_alarms.sql
```

#### Database Maintenance
```bash
#!/bin/bash
# db-maintenance.sh - Database optimization

ALARM_DB="$HOME/.config/hypr/ytmusic_alarms.db"

# Backup before maintenance
cp "$ALARM_DB" "${ALARM_DB}.backup.$(date +%s)"

# Optimize database
sqlite3 "$ALARM_DB" "VACUUM;"

# Rebuild indexes
sqlite3 "$ALARM_DB" "REINDEX;"

# Analyze for query optimization
sqlite3 "$ALARM_DB" "ANALYZE;"

# Check integrity
sqlite3 "$ALARM_DB" "PRAGMA integrity_check;"

echo "Database maintenance complete"
```

## 🎨 Custom Themes

### Zenity Theme Customization

Create custom theme file `~/.config/zenity/themes/ytmusic-alarm.css`:

```css
/* YouTube Music Alarm Custom Theme */

window {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #ffffff;
    border-radius: 12px;
}

button {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: bold;
}

button:hover {
    background: linear-gradient(135deg, #f5576c 0%, #f093fb 100%);
}

entry {
    background: rgba(255, 255, 255, 0.1);
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.3);
    border-radius: 6px;
    padding: 8px;
}

label {
    color: white;
    font-weight: bold;
}

progressbar {
    border-radius: 4px;
}

progressbar trough {
    background: rgba(255, 255, 255, 0.2);
    border-radius: 4px;
}

progressbar progress {
    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    border-radius: 4px;
}
```

### Apply Custom Theme
```bash
# Set theme for current session
export ZENITY_THEME="ytmusic-alarm"
./ytmusic-alarm.sh app

# Or create wrapper script
cat > ytmusic-alarm-themed.sh << 'EOF'
#!/bin/bash
export ZENITY_THEME="ytmusic-alarm"
cd "$(dirname "$0")"
./ytmusic-alarm.sh "$@"
EOF
chmod +x ytmusic-alarm-themed.sh
```

## 🔌 API Usage

### Command Line API

#### Get System Status
```bash
# JSON output for scripting
./ytmusic-alarm.sh status-json

# Simple status check
./ytmusic-alarm.sh is-running && echo "Running" || echo "Stopped"

# Get next alarm time
next_alarm=$(./ytmusic-alarm.sh next-alarm)
echo "Next alarm: $next_alarm"
```

#### Programmatic Alarm Control
```bash
#!/bin/bash
# api-example.sh - Programmatic alarm control

ALARM_SCRIPT="$HOME/git/ytmusic-alarm/ytmusic-alarm.sh"

# Add alarm programmatically
add_alarm() {
    local time="$1"
    local music="$2"
    local days="$3"
    local volume="${4:-70}"
    
    "$ALARM_SCRIPT" add "$time" "$music" 0 "$days" "$volume"
}

# Enable/disable alarms
toggle_alarm() {
    local alarm_id="$1"
    local action="$2"  # enable|disable
    
    # This would require adding this functionality to the main script
    echo "Feature coming soon"
}

# Usage examples
add_alarm "07:30" "morning energy" "mon-fri" 80
add_alarm "22:00" "sleep music" "mon-sun" 30
```

## 🔄 System Integration

### Systemd Service

Create `~/.config/systemd/user/ytmusic-alarm.service`:

```ini
[Unit]
Description=YouTube Music Alarm Daemon
After=network.target sound.target
Wants=network.target sound.target

[Service]
Type=simple
ExecStart=%h/git/ytmusic-alarm/ytmusic-alarm.sh daemon
ExecStop=%h/git/ytmusic-alarm/ytmusic-alarm.sh stop
Restart=on-failure
RestartSec=5

# Environment
Environment=DISPLAY=:0
Environment=XAUTHORITY=%h/.Xauthority

[Install]
WantedBy=default.target
```

Enable and start:
```bash
systemctl --user enable ytmusic-alarm.service
systemctl --user start ytmusic-alarm.service
systemctl --user status ytmusic-alarm.service
```

### Cron Integration

#### Daily Alarm Export
```bash
# Add to crontab: crontab -e
0 2 * * * /home/snotacus/git/ytmusic-alarm/scripts/backup-alarms.sh backup
```

#### Weekly Database Maintenance
```bash
# Add to crontab
0 3 * * 0 /home/snotacus/git/ytmusic-alarm/scripts/db-maintenance.sh
```

### Desktop Notifications

#### Custom Notification Script
```bash
#!/bin/bash
# alarm-notify.sh - Custom alarm notifications

ALARM_SCRIPT="$HOME/git/ytmusic-alarm/ytmusic-alarm.sh"

# Send notification when alarm triggers
send_alarm_notification() {
    local alarm_name="$1"
    local alarm_time="$2"
    
    notify-send -u critical -i "audio-volume-high" \
        "⏰ Alarm Triggered" \
        "$alarm_name at $alarm_time\nClick to open alarm manager" \
        -a "YouTube Music Alarm"
}

# Monitor alarm triggers (this would integrate with the main script)
monitor_alarms() {
    while true; do
        # Check for recently triggered alarms
        # This is a conceptual example - actual implementation would vary
        sleep 30
done
}
```

---

**Need even more advanced features?** 
Check the [GitHub repository](https://github.com/SnotacusNexus/Ytmusic-alarm) for the latest developments and contribute your own ideas!