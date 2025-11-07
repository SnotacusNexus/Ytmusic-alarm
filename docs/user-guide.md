# 🎵 YouTube Music Alarm - User Guide

## 📖 Table of Contents
- [Getting Started](#getting-started)
- [Desktop Application](#desktop-application)
- [Alarm Management](#alarm-management)
- [Music Integration](#music-integration)
- [Advanced Features](#advanced-features)
- [Troubleshooting](#troubleshooting)

## 🚀 Getting Started

### Installation
```bash
# Clone the repository
git clone https://github.com/SnotacusNexus/Ytmusic-alarn.git
cd ytmusic-alarm

# Run the installation script
./install-hyprland.sh
```

### First Run
1. Launch the application: `./ytmusic-alarm.sh app`
2. The main interface will open showing an empty alarm list
3. Click "➕ Add Alarm" to create your first alarm

## 🖥️ Desktop Application

### Main Interface

The main application window provides:

- **Alarm List**: Shows all configured alarms with status indicators
- **Selection**: Click any alarm to select it (highlighted)
- **Action Buttons**: Appear when an alarm is selected
- **Global Menu**: Access system-wide settings and tools
- **Status Bar**: Real-time system status information

### Navigation

- **Select Alarms**: Click any alarm in the list to select it
- **Context Actions**: Right-click style actions available for selected alarms
- **Global Settings**: Click the gear icon ⚙️ for system configuration
- **Add Alarm**: Use the "➕ Add Alarm" button to create new alarms

## ⏰ Alarm Management

### Creating Alarms

#### Using the GUI
1. Click "➕ Add Alarm" button
2. Fill in the alarm details:
   - **Name**: Descriptive name for the alarm
   - **Time**: 24-hour format (07:30, 13:45, etc.)
   - **Music Query**: YouTube Music search term
   - **Mode**: Stream (0) or Download (1)
   - **Days**: mon-fri, sat,sun, or specific combinations
   - **Volume**: 0-100% volume level
   - **Enabled**: Toggle alarm on/off

#### Using Command Line
```bash
# Basic alarm
./ytmusic-alarm.sh add 07:30 "morning energy" 0 mon-fri 80

# Weekend alarm
./ytmusic-alarm.sh add 09:00 "weekend chill" 1 sat,sun 60

# Specific days
./ytmusic-alarm.sh add 08:15 "workout music" 0 mon,wed,fri 90
```

### Editing Alarms

1. **Select the alarm** by clicking it in the list
2. **Click "✏️ Edit"** button or use right-click menu
3. **Modify settings** in the edit dialog
4. **Save changes** to update the alarm

### Deleting Alarms

1. **Select the alarm** by clicking it in the list
2. **Click "🗑️ Delete"** button or use right-click menu
3. **Confirm deletion** in the confirmation dialog

### Testing Alarms

1. **Select the alarm** by clicking it in the list
2. **Click "▶️ Test"** button
3. **Music will play** for 30 seconds at the configured volume
4. **Stop playback** by clicking "⏹️ Stop" or waiting for timeout

## 🎵 Music Integration

### Stream Mode (Recommended)
- **Pros**: Fast setup, no storage used, always current
- **Cons**: Requires internet connection
- **Best for**: Most users, reliable internet connections

### Download Mode
- **Pros**: Works offline, consistent playback
- **Cons**: Uses storage, requires initial download
- **Best for**: Unreliable internet, specific song preferences

### Music Search Tips
- **Be specific**: "wake up energetic music 2024"
- **Use artists**: "Taylor Swift morning songs"
- **Try genres**: "lo-fi study music"
- **Test first**: Use the test feature before setting alarms

### Volume Control
- **0-30%**: Very quiet, background music
- **30-60%**: Normal listening volume
- **60-80%**: Wake-up volume (recommended)
- **80-100%**: Very loud, use with caution

## ⚙️ Advanced Features

### Global Settings

Access via the gear icon ⚙️ in the main interface:

#### Snooze Settings
- **Snooze Duration**: 5, 10, 15, 30, or 60 minutes
- **Snooze Resume Volume**: Volume level when snooze ends
- **Max Snooze Count**: Limit consecutive snoozes

#### Player Settings
- **Default Player**: mpv (recommended), vlc, or mplayer
- **Player Options**: Custom command-line arguments

#### System Settings
- **Alarm Popup**: Enable/disable popup notifications
- **Logging**: Enable detailed system logging
- **Auto-start**: Start daemon on system boot

### Hyprland Integration

#### Keybinds (Automatically Installed)
```ini
# YouTube Music Alarm keybinds
bind = , F12, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh app
bind = , F11, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10
bind = , F10, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop
```

#### Custom Keybinds
Add to your `~/.config/hypr/hyprland.conf`:
```ini
# Custom alarm controls
bind = SUPER, A, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh app
bind = SUPER, S, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 5
bind = SUPER, D, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh cancel-snooze
```

### Alarm Popup

When an alarm triggers:
- **Always-on-top window** appears
- **Cannot be missed** - covers other windows
- **Two buttons**: Snooze and Dismiss
- **Auto-dismisses** after selection

### Snooze System

- **Multiple snoozes**: Can snooze multiple times
- **Volume ramp**: Gradual volume increase
- **Smart resume**: Continues from where it left off
- **Cancel anytime**: Use `./ytmusic-alarm.sh cancel-snooze`

## 🔧 Troubleshooting

### Common Issues

#### Application Won't Start
```bash
# Check dependencies
command -v zenity && command -v sqlite3 && command -v yt-dlp && command -v mpv

# Test basic functionality
./ytmusic-alarm.sh test
```

#### Music Not Playing
- Check internet connection
- Test YouTube Music access: `./ytmusic-alarm.sh search "test"`
- Verify volume settings in alarm and system
- Try different music query

#### Alarms Not Triggering
- Check daemon status: `./ytmusic-alarm.sh status`
- Verify alarm times and days
- Check system logs: `tail -f ~/.config/hypr/ytmusic_alarm.log`
- Ensure alarm is enabled

#### GUI Issues
- Restart the application
- Check zenity installation
- Verify display server is running
- Try running from terminal for error messages

### Debug Mode

```bash
# Run with debug output
bash -x ytmusic-alarm.sh app

# Check specific functions
./ytmusic-alarm.sh status
./ytmusic-alarm.sh gui-status

# View system logs
tail -f ~/.config/hypr/ytmusic_alarm.log
```

### File Locations

- **Application**: `~/git/ytmusic-alarm/ytmusic-alarm.sh`
- **Database**: `~/.config/hypr/ytmusic_alarms.db`
- **Logs**: `~/.config/hypr/ytmusic_alarm.log`
- **Downloads**: `~/Music/ytmusic-alarms/`
- **Cache**: `~/.cache/ytmusic-alarms/`

## 🎯 Best Practices

### Alarm Setup
1. **Test first** - Always test alarms before relying on them
2. **Use descriptive names** - Easier to manage multiple alarms
3. **Set appropriate volume** - Balance wake-up effectiveness and comfort
4. **Consider internet reliability** - Choose stream or download accordingly

### System Maintenance
1. **Regular backups** - Export alarm database periodically
2. **Clear cache** - Remove old downloaded files if needed
3. **Update regularly** - Check for new versions and features
4. **Monitor logs** - Check for any system issues

### Performance Tips
1. **Use stream mode** for most alarms to save storage
2. **Limit downloaded music** to essential favorites
3. **Close application** when not managing alarms
4. **Use keybinds** for quick access to common functions

---

**Need more help?** Check the [troubleshooting guide](troubleshooting.md) or [open an issue](https://github.com/SnotacusNexus/Ytmusic-alarn/issues) on GitHub!