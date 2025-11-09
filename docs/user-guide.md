# 🎵 YouTube Music Alarm - User Guide

## 📖 Table of Contents

- [Getting Started](#getting-started)
- [Desktop Application](#desktop-application)
- [Alarm Management](#alarm-management)
- [Music Integration](#music-integration)
- [Advanced Features](#advanced-features)
- [Troubleshooting](#troubleshooting)

## 🚀 Getting Started

### System Requirements

- **Python 3.13.7 or newer** - Required for full Unicode emoji support in Tkinter GUI
- **Linux desktop environment** - Optimized for Hyprland, works with others
- **System fonts with Unicode support** - For proper emoji display
- **Internet connection** - For YouTube Music streaming

**Why Python 3.13.7+?** This version includes critical Unicode improvements in Tkinter that enable proper rendering of emojis and special characters used throughout the interface.

### Installation

**1. Verify Python Version**
```bash
python3 --version
```
If not Python 3.13.7+, install it first (see [Python Installation Guide](../README.md#python-3137-installation)).

**2. Install the Application**
```bash
# Clone the repository
git clone https://github.com/SnotacusNexus/Ytmusic-alarm.git
cd ytmusic-alarm

# Run the installation script
./install-hyprland.sh
```

### First Run

1. Launch the application: `./ytmusic-alarm.sh app` (recommended) or `./ytmusic-alarm.sh tk` (alternative)
2. The main interface will open showing an empty alarm list
3. Click "➕ Add Alarm" to create your first alarm

**GUI Options:**

- **Tkinter GUI** (`./ytmusic-alarm.sh app`): Modern desktop application with native widgets and dark mode support
- **Alternative Command** (`./ytmusic-alarm.sh tk`): Same as above, alternative command

## 🖥️ Desktop Application

### Main Interface

#### Tkinter GUI with System Tray (Recommended)

The Tkinter desktop application provides:

- **Native Desktop App**: Full desktop application experience
- **System Tray Integration**: Minimize to tray, background operation
- **Background Daemon**: Continuous alarm checking independent of GUI
- **Alarm List**: Shows all configured alarms with status indicators
- **Selection**: Click any alarm to select it (highlighted)
- **Action Buttons**: Appear when an alarm is selected
- **Real-time Status**: Live system status updates
- **Responsive Design**: Smooth, native desktop experience
- **Dark Mode Support**: Modern dark theme for comfortable viewing
- **Professional Interface**: Clean, modern desktop application
- **Tray Menu**: Quick access to common functions from system tray

### Navigation

#### Tkinter GUI with System Tray

- **Select Alarms**: Click any alarm in the list to select it
- **Action Buttons**: Edit, Delete, Toggle, Test buttons appear when alarm selected
- **Real-time Updates**: Status automatically refreshes every 5 seconds
- **Add Alarm**: Use the "➕ Add New Alarm" button to create new alarms
- **Dark Mode**: Modern dark theme for comfortable viewing
- **Professional Interface**: Clean, modern desktop application
- **Unicode Support**: Full emoji and special character display (requires Python 3.13.7+)
- **System Tray**: Minimize to tray instead of quitting
- **Background Daemon**: Continuous alarm checking independent of GUI
- **Tray Menu**: Quick access to common functions from system tray

## ⏰ Alarm Management

### Creating Alarms

#### Using the Tkinter GUI

1. Click "➕ Add New Alarm" button
2. Fill in the alarm details in the dialog:
   - **Alarm Name**: Descriptive name for the alarm
   - **Time**: 24-hour format (07:30, 13:45, etc.)
   - **Music Query**: YouTube Music search term
   - **Mode**: Stream or Download
   - **Days**: mon-fri, weekends, or comma-separated
   - **Volume**: 1-100% volume level
   - **Enabled**: Yes or No toggle
3. Click "Test Query" to verify music search
4. Click "OK" to save the alarm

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

#### Tkinter GUI

1. **Select the alarm** by clicking it in the list
2. **Click "✏️ Edit Selected"** button
3. **Modify settings** in the edit dialog
4. **Click "OK"** to save changes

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
- **System Tray**: Minimize to tray instead of quitting
- **Background Daemon**: Continuous alarm checking in background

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

### System Tray & Background Daemon

The system provides comprehensive background operation through system tray integration and a dedicated daemon process.

#### System Tray Features

- **Minimize to Tray**: Closing the window minimizes to system tray instead of quitting
- **Tray Icon**: Shows application status with custom alarm clock icon
- **Context Menu**: Right-click tray icon for quick access to:
  - **Show Window**: Restore the main application window
  - **Check Alarms**: Manually trigger alarm checking
  - **Stop Playback**: Stop any currently playing music
  - **Quit**: Exit the application completely

#### Background Daemon

- **Continuous Monitoring**: Runs independently of GUI, checking alarms every 30 seconds
- **Automatic Startup**: Can be configured to start with system boot
- **Music Playback**: Handles alarm-triggered music playback
- **Status Monitoring**: Tracks playback and snooze status

#### Usage

```bash
# Start application in system tray (minimized)
./ytmusic-alarm.sh tray

# Start background daemon for continuous alarm checking
./ytmusic-alarm.sh daemon-start

# Check daemon status
./ytmusic-alarm.sh daemon-status

# Stop background daemon
./ytmusic-alarm.sh daemon-stop

# Restart daemon
./ytmusic-alarm.sh daemon-restart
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
python3 -c "import tkinter" && command -v sqlite3 && command -v yt-dlp && command -v mpv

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
- Check Tkinter installation: `python3 -c "import tkinter"`
- Verify display server is running
- Try running from terminal for error messages
- **Unicode display issues**: Ensure Python 3.13.7+ is installed for proper emoji rendering
- **Broken characters**: Install Unicode fonts: `sudo apt install fonts-noto-color-emoji`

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
