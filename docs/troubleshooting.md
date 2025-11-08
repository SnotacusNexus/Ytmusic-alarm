# 🔧 Troubleshooting Guide

## 🚨 Quick Fixes

### Application Won't Start

**Symptoms:**
- `./ytmusic-alarm.sh app` shows error
- GUI doesn't open
- Script exits immediately

**Solutions:**
```bash
# Check Python version (must be 3.13.7+ for Unicode support)
python3 --version
echo "Required: Python 3.13.7+ for Unicode emoji support"

# Check all dependencies
python3 -c "import tkinter" && echo "✓ tkinter installed" || echo "✗ tkinter missing"
command -v sqlite3 && echo "✓ sqlite3 installed" || echo "✗ sqlite3 missing"
command -v yt-dlp && echo "✓ yt-dlp installed" || echo "✗ yt-dlp missing"
command -v mpv && echo "✓ mpv installed" || echo "✗ mpv missing"

# Install missing dependencies (Ubuntu/Debian)
sudo apt update
sudo apt install python3-tk sqlite3 yt-dlp mpv

# Install missing dependencies (Arch Linux)
sudo pacman -S tk sqlite yt-dlp mpv

# Test basic functionality
./ytmusic-alarm.sh test
```

### Music Not Playing

**Symptoms:**
- Alarm triggers but no sound
- Test playback fails
- Error messages about music playback

**Solutions:**
```bash
# Test YouTube Music access
./ytmusic-alarm.sh search "test music"

# Test basic audio playback
mpv --no-video "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Check system volume
pactl list sinks | grep -A 10 "State:"

# Test with different music query
./ytmusic-alarm.sh add 12:00 "lo-fi study music" 0 mon-fri 50
./ytmusic-alarm.sh test-latest
```

### Alarms Not Triggering

**Symptoms:**
- Alarms set but don't go off
- No alarm popup appears
- System time seems correct

**Solutions:**
```bash
# Check daemon status
./ytmusic-alarm.sh status

# Start daemon if not running
./ytmusic-alarm.sh start

# Check alarm database
sqlite3 ~/.config/hypr/ytmusic_alarms.db "SELECT * FROM alarms;"

# Verify system time
date

# Check logs for errors
tail -f ~/.config/hypr/ytmusic_alarm.log

# Test immediate alarm (set for current time + 1 minute)
current_time=$(date +%H:%M)
./ytmusic-alarm.sh add "$current_time" "test alarm" 0 mon-fri 50
```

### GUI Issues

**Symptoms:**
- Tkinter window doesn't appear
- Application freezes
- Buttons don't respond
- **Unicode display issues**: Squares or broken characters instead of emojis

**Solutions:**
```bash
# Run from terminal to see errors
./ytmusic-alarm.sh app

# Check display server
echo $DISPLAY

# Test Tkinter directly
python3 -c "import tkinter; tkinter.Tk().mainloop()"

# Restart display manager (if using X11)
sudo systemctl restart display-manager

# For Wayland/Hyprland, restart compositor
hyprctl dispatch exit

# Unicode display issues - check Python version
python3 --version
echo "Required: Python 3.13.7+ for Unicode emoji support"

# Install Unicode fonts if needed
sudo apt install fonts-noto-color-emoji
```

## 🔍 Detailed Diagnostics

### System Check Script

Create a diagnostic script:
```bash
#!/bin/bash
echo "=== YouTube Music Alarm System Check ==="

# Dependencies check
echo "1. Checking dependencies..."
for cmd in sqlite3 yt-dlp mpv; do
    if command -v "$cmd" >/dev/null 2>&1; then
        echo "   ✓ $cmd: $(which $cmd)"
    else
        echo "   ✗ $cmd: MISSING"
    fi
done

# Tkinter check
echo "2. Checking Tkinter..."
if python3 -c "import tkinter" >/dev/null 2>&1; then
    echo "   ✓ Tkinter: available"
else
    echo "   ✗ Tkinter: MISSING - install python3-tk"
fi

# File permissions check
echo "2. Checking file permissions..."
if [[ -x "ytmusic-alarm.sh" ]]; then
    echo "   ✓ ytmusic-alarm.sh: executable"
else
    echo "   ✗ ytmusic-alarm.sh: NOT executable - run: chmod +x ytmusic-alarm.sh"
fi

# Database check
echo "3. Checking database..."
if [[ -f "$HOME/.config/hypr/ytmusic_alarms.db" ]]; then
    echo "   ✓ Database exists: $HOME/.config/hypr/ytmusic_alarms.db"
    alarm_count=$(sqlite3 "$HOME/.config/hypr/ytmusic_alarms.db" "SELECT COUNT(*) FROM alarms;" 2>/dev/null || echo "0")
    echo "   ✓ Alarms in database: $alarm_count"
else
    echo "   ✗ Database missing"
fi

# Audio check
echo "4. Checking audio system..."
if command -v pactl >/dev/null 2>&1; then
    sink_count=$(pactl list sinks short | wc -l)
    echo "   ✓ Audio sinks: $sink_count"
else
    echo "   ⚠ PulseAudio not detected (using ALSA)"
fi

echo "=== Check Complete ==="
```

### Network Issues

**YouTube Music Blocked:**
```bash
# Test YouTube connectivity
curl -I https://music.youtube.com

# Test with different DNS
sudo systemctl restart systemd-resolved

# Check firewall rules
sudo ufw status
```

**Proxy Settings:**
```bash
# Set proxy for yt-dlp (if needed)
export HTTP_PROXY="http://proxy:port"
export HTTPS_PROXY="https://proxy:port"
./ytmusic-alarm.sh search "test"
```

### Database Corruption

**Symptoms:**
- Alarms disappear
- Application crashes on startup
- Database errors in logs

**Solutions:**
```bash
# Backup current database
cp "$HOME/.config/hypr/ytmusic_alarms.db" "$HOME/.config/hypr/ytmusic_alarms.db.backup"

# Check database integrity
sqlite3 "$HOME/.config/hypr/ytmusic_alarms.db" "PRAGMA integrity_check;"

# Recreate database if corrupted
rm "$HOME/.config/hypr/ytmusic_alarms.db"
./ytmusic-alarm.sh init-db

# Restore from backup if available
cp "$HOME/.config/hypr/ytmusic_alarms.db.backup" "$HOME/.config/hypr/ytmusic_alarms.db"
```

## 🐛 Common Error Messages

### "tkinter: No module named 'tkinter'"
**Solution:** Install Tkinter package
```bash
sudo apt install python3-tk  # Ubuntu/Debian
sudo pacman -S tk            # Arch Linux
```

### Unicode Display Issues (Squares/Broken Characters)
**Symptoms:** Emojis show as squares or broken characters instead of proper icons
**Solution:** Upgrade to Python 3.13.7+ and install Unicode fonts
```bash
# Check current Python version
python3 --version

# Install Python 3.13.7 (Ubuntu/Debian)
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.13 python3.13-tk

# Install Unicode fonts
sudo apt install fonts-noto-color-emoji

# Verify Unicode support
python3.13 -c "import tkinter; print('Tkinter Unicode support: ✓')"
```

### "sqlite3: command not found"
**Solution:** Install sqlite3 package
```bash
sudo apt install sqlite3  # Ubuntu/Debian
sudo pacman -S sqlite     # Arch Linux
```

### "yt-dlp: command not found"
**Solution:** Install yt-dlp
```bash
sudo apt install yt-dlp    # Ubuntu/Debian
sudo pacman -S yt-dlp      # Arch Linux
# Or use pip
pip install yt-dlp
```

### "mpv: command not found"
**Solution:** Install mpv media player
```bash
sudo apt install mpv  # Ubuntu/Debian
sudo pacman -S mpv    # Arch Linux
```

### "Cannot open display"
**Solution:** Display server issue
```bash
# Check DISPLAY variable
echo $DISPLAY

# For remote sessions, enable X11 forwarding
ssh -X user@host

# For Wayland, ensure proper environment
env | grep WAYLAND

# Test Tkinter display
python3 -c "import tkinter; tkinter.Tk().mainloop()"
```

### "Database is locked"
**Solution:** Multiple instances running
```bash
# Stop all instances
./ytmusic-alarm.sh stop
pkill -f "ytmusic-alarm"

# Remove lock files
rm -f ~/.config/hypr/ytmusic_alarms.db-journal

# Restart application
./ytmusic-alarm.sh app
```

## 🔄 Performance Optimization

### Slow Application Startup
```bash
# Clear cache
rm -rf ~/.cache/ytmusic-alarms/*

# Reduce downloaded music
find ~/Music/ytmusic-alarms -name "*.mp3" -mtime +30 -delete

# Optimize database
sqlite3 ~/.config/hypr/ytmusic_alarms.db "VACUUM;"
```

### High CPU Usage
```bash
# Check running processes
ps aux | grep ytmusic-alarm

# Monitor resource usage
top -p $(pgrep -f "ytmusic-alarm")

# Reduce check frequency (edit script)
# Change: while sleep 60; do ... done
# To: while sleep 300; do ... done
```

## 📊 Log Analysis

### Understanding Log Messages

**Normal Operation:**
```
[INFO] Alarm check started
[INFO] No alarms to trigger
[INFO] Daemon running normally
```

**Alarm Triggered:**
```
[INFO] Alarm triggered: Morning Wake-up
[INFO] Playing music: wake up music
[INFO] Music playback started (PID: 12345)
```

**Error Messages:**
```
[ERROR] Music playback failed: Network error
[ERROR] Database query failed: no such table
[ERROR] Zenity dialog failed: cannot open display
```

### Enabling Debug Logging

```bash
# Edit the script to enable debug mode
# Find: LOG_LEVEL="INFO"
# Change to: LOG_LEVEL="DEBUG"

# Or run with debug output
bash -x ytmusic-alarm.sh app 2>&1 | tee debug.log
```

## 🆘 Emergency Recovery

### Complete Reset
```bash
# Stop everything
./ytmusic-alarm.sh stop
pkill -f "ytmusic-alarm"
pkill -f "mpv"

# Remove all data
rm -f ~/.config/hypr/ytmusic_alarms.db
rm -f ~/.config/hypr/ytmusic_alarm.log
rm -rf ~/.cache/ytmusic-alarms
rm -rf ~/Music/ytmusic-alarms

# Fresh start
./ytmusic-alarm.sh init-db
./ytmusic-alarm.sh app
```

### Manual Alarm Creation
```bash
# When GUI fails, use command line
./ytmusic-alarm.sh add 07:30 "backup alarm" 0 mon-fri 70

# Verify alarm was created
./ytmusic-alarm.sh list

# Test manually
./ytmusic-alarm.sh play "test music" 0 50
```

---

**Still having issues?** 
- Check the [GitHub Issues](https://github.com/SnotacusNexus/Ytmusic-alarn/issues)
- Create a new issue with detailed error information
- Include your system information and log files