# Basic Setup Examples

## Quick Start Guide

### 1. System Requirements
- **Python 3.13.7 or newer** - Required for full Unicode emoji support
- **Linux desktop environment** - Optimized for Hyprland
- **Internet connection** - For YouTube Music streaming

### 2. Installation
```bash
# Clone and install
git clone https://github.com/SnotacusNexus/Ytmusic-alarm.git
cd ytmusic-alarm

# Verify Python version first
python3 --version

# Run installation (will check Python version)
./install-hyprland.sh
```

**Important:** Python 3.13.7+ is required for proper emoji display in the Tkinter GUI. Older versions may show squares or broken characters.

### 2. First Alarm Setup

#### Using the Desktop Application (Recommended)
```bash
# Tkinter GUI (Recommended)
./ytmusic-alarm.sh tk

# Legacy Zenity GUI
./ytmusic-alarm.sh app

Then:
1. Click **"➕ Add New Alarm"**
2. Configure:
   - **Time**: `07:30`
   - **Music Query**: `morning energy music`
   - **Mode**: `Stream` (0)
   - **Days**: `mon-fri`
   - **Volume**: `70`

#### Using Command Line
```bash
# Add a morning alarm
./ytmusic-alarm.sh add 07:30 "morning energy music" 0 mon-fri 70

# Add a weekend alarm
./ytmusic-alarm.sh add 09:00 "weekend chill" 0 sat,sun 60
```

### 3. Test Your Alarm
```bash
# Test playback
./ytmusic-alarm.sh play "test music" 0 50

# Or test a specific alarm
./ytmusic-alarm.sh tk
# Then select an alarm and click "🎵 Test Playback"
```

## Common Alarm Examples

### Work Week Alarms
```bash
# Monday-Friday wake-up
./ytmusic-alarm.sh add 06:30 "wake up energy" 0 mon-fri 75

# Mid-day break
./ytmusic-alarm.sh add 12:00 "lunch time music" 0 mon-fri 60

# End of work day
./ytmusic-alarm.sh add 17:00 "end of day vibes" 0 mon-fri 65
```

### Weekend Alarms
```bash
# Saturday sleep-in
./ytmusic-alarm.sh add 09:00 "weekend morning" 0 sat 60

# Sunday relaxation
./ytmusic-alarm.sh add 10:00 "sunday chill" 0 sun 55
```

### Study/Work Session Alarms
```bash
# Focus sessions
./ytmusic-alarm.sh add 08:00 "focus music" 0 mon-fri 50
./ytmusic-alarm.sh add 10:00 "study lofi" 0 mon-fri 45
./ytmusic-alarm.sh add 14:00 "deep work" 0 mon-fri 50

# Break reminders
./ytmusic-alarm.sh add 09:45 "break time" 0 mon-fri 40
./ytmusic-alarm.sh add 11:45 "stretch break" 0 mon-fri 40
```

## Music Query Examples

### By Mood
```bash
# Energy and motivation
"morning energy"
"workout motivation"
"focus concentration"

# Relaxation
"chill lofi"
"relaxing ambient"
"calm meditation"

# Specific genres
"jazz morning"
"classical study"
"electronic focus"
```

### By Artist/Song
```bash
# Specific artists
"Taylor Swift"
"Hans Zimmer"
"Daft Punk"

# Song titles
"Bohemian Rhapsody"
"Blinding Lights"
"Shape of You"

# Playlists
"morning motivation playlist"
"study focus music"
"workout energy mix"
```

## Volume Guidelines

- **Morning alarms**: 70-80% (wake up effectively)
- **Daytime reminders**: 50-60% (noticeable but not disruptive)
- **Evening alarms**: 40-50% (softer for winding down)
- **Focus sessions**: 45-55% (background level)

## Mode Selection

### Stream Mode (0)
- **Pros**: Fast setup, no storage used
- **Cons**: Requires internet, potential buffering
- **Best for**: Frequently changing music, testing

### Download Mode (1)
- **Pros**: Reliable playback, works offline
- **Cons**: Uses disk space, slower first setup
- **Best for**: Daily alarms, reliable wake-up

## Day Combinations

```bash
# Standard work week
mon-fri

# Weekends only
sat,sun

# Specific days
mon,wed,fri

# All days
mon,tue,wed,thu,fri,sat,sun

# Custom combinations
tue,thu,sat
mon,wed,fri,sun
```

## Hyprland Keybind Examples

Add to your `~/.config/hypr/hyprland.conf`:

```ini
# YouTube Music Alarm System Keybinds
bind = , F12, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh tk
bind = , F11, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10
bind = , F10, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop
bind = SUPER_SHIFT, A, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh status

# Quick alarm toggles
bind = SUPER_CTRL, 1, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh toggle 1
bind = SUPER_CTRL, 2, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh toggle 2
```

## Troubleshooting Common Issues

### Alarm Not Triggering
- Check if daemon is running: `./ytmusic-alarm.sh status`
- Verify alarm time and days
- Check system volume

### Music Not Playing
- Test internet connection
- Try different music query
- Check if yt-dlp is working: `yt-dlp --version`

### Application Won't Start
- Verify dependencies: `./install-hyprland.sh`
- Check file permissions: `chmod +x ytmusic-alarm.sh`
- **Unicode display issues**: Ensure Python 3.13.7+ is installed for proper emoji rendering
- **Broken characters**: Install Unicode fonts: `sudo apt install fonts-noto-color-emoji`

## Next Steps

After basic setup, explore:
- [Advanced Features](../docs/advanced-features.md)
- [Global Settings](../README.md#global-settings)
- [Troubleshooting Guide](../docs/troubleshooting.md)