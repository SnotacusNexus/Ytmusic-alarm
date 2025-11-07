# 🎵 YouTube Music Alarm System

> **Wake up to your favorite YouTube Music with a beautiful, feature-rich desktop alarm application**

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Platform: Linux](https://img.shields.io/badge/Platform-Linux-orange.svg)](https://github.com/snotacus/ytmusic-alarm)
[![Hyprland](https://img.shields.io/badge/Desktop-Hyprland-purple.svg)](https://hyprland.org)

A powerful, feature-packed alarm system that integrates with YouTube Music to wake you up with your favorite songs. Built specifically for modern Linux desktops with full Hyprland support.

## 🚀 **Why This Alarm System Rocks**

### 🎨 **Beautiful Desktop Application**
- **Not just scripts** - Full desktop application experience
- **Selectable alarm list** - Click any alarm to select it
- **Context-aware buttons** - Actions appear when alarms are selected
- **Real-time status display** - See what's playing and snooze status

### ⏰ **Advanced Alarm Features**
- **YouTube Music Integration** - Stream or download your favorite songs
- **Smart Snooze System** - Customizable durations with resume volume
- **Always-on-top Popup** - Can't miss alarm notifications
- **Day-based Scheduling** - Set different alarms for different days
- **Volume Control** - Set perfect wake-up volume levels

### 🛠️ **Technical Excellence**
- **SQLite Database** - Reliable alarm storage and management
- **Zenity GUI** - Clean, native desktop interface
- **Hyprland Optimized** - Perfect integration with modern Wayland
- **Systemd Ready** - Optional background daemon operation

## 📸 **Screenshots**

### Main Application Interface
![Main Interface](screenshots/main-interface.png)
*Clean, professional desktop application with selectable alarms and real-time status*

### Alarm Popup
![Alarm Popup](screenshots/alarm-popup.png)
*Always-on-top popup with snooze and dismiss buttons - can't be missed!*

### Global Settings
![Global Settings](screenshots/global-settings.png)
*Comprehensive system configuration with additional tools*

## 🎯 **Key Features**

### 🎵 **Music Integration**
- **Stream Mode**: Play directly from YouTube Music (fast setup)
- **Download Mode**: Save music locally for reliable playback
- **Smart Search**: Find music with YouTube Music search
- **Volume Control**: Set perfect wake-up volume (0-100%)

### ⏰ **Alarm Management**
- **Click-to-Select**: Click any alarm in the list to select it
- **Context Menu**: Right-click style actions for selected alarms
- **Day Scheduling**: mon-fri, weekends, or specific day combinations
- **Enable/Disable**: Toggle alarms on and off easily
- **Test Playback**: Preview alarm sounds before they trigger

### 🔧 **System Features**
- **Global Settings**: Snooze duration, volume, player selection
- **Log Viewer**: Built-in system log viewing
- **Database Backup**: One-click alarm database backup
- **Sound Testing**: Test alarm sounds with sample music
- **Auto-refresh**: Real-time status updates

### 🎮 **User Experience**
- **Application Feel**: Not just script dialogs - proper desktop app
- **Visual Feedback**: Clear selection indicators and status
- **Error Handling**: Helpful error messages and validation
- **Quick Actions**: Fast access to common functions

## 🚀 **Quick Start**

### Installation
```bash
# Clone the repository
git clone https://github.com/snotacus/ytmusic-alarm.git
cd ytmusic-alarm

# Run the installation script
./install-hyprland.sh
```

### First Alarm Setup
```bash
# Launch the application
./ytmusic-alarm.sh app

# Or use CLI to add your first alarm
./ytmusic-alarm.sh add 07:30 "morning energy music" 0 mon-fri 70
```

## 📋 **Usage**

### Desktop Application (Recommended)
```bash
./ytmusic-alarm.sh app
```

**Interface Features:**
- **Alarm List**: Shows all configured alarms with status
- **Selection**: Click any alarm to select it
- **Actions**: Edit, Delete, Toggle, Test buttons appear when alarm selected
- **Global Menu**: Access system settings and tools
- **Status Display**: Real-time playback and snooze information

### Command Line Interface
```bash
# Add alarm
./ytmusic-alarm.sh add 07:30 "wake up music" 0 mon-fri 80

# List alarms
./ytmusic-alarm.sh list

# Test playback
./ytmusic-alarm.sh play "test music" 0 50

# Snooze control
./ytmusic-alarm.sh snooze 10
./ytmusic-alarm.sh cancel-snooze

# System management
./ytmusic-alarm.sh start    # Start daemon
./ytmusic-alarm.sh stop     # Stop daemon
./ytmusic-alarm.sh status   # System status
```

### Hyprland Keybinds
Add to your `~/.config/hypr/hyprland.conf`:
```ini
# YouTube Music Alarm keybinds
bind = , F12, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh app
bind = , F11, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10
bind = , F10, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop
```

## ⚙️ **Configuration**

### Alarm Options
- **Time**: 24-hour format (07:30, 13:45, etc.)
- **Music Query**: YouTube Music search term
- **Mode**: 0=Stream, 1=Download
- **Days**: mon-fri, sat,sun, or specific combinations
- **Volume**: 0-100% volume level

### Global Settings
Access via "⚙️ Global Settings" in the application:
- **Snooze Duration**: 5, 10, 15, 30, 60 minutes
- **Snooze Resume Volume**: Volume when snooze ends
- **Default Player**: mpv, vlc, or mplayer
- **Alarm Popup**: Enable/disable popup notifications
- **Logging**: Enable system logging

## 🛠️ **Installation Details**

### Dependencies
```bash
# Required packages
sudo apt install zenity sqlite3 yt-dlp mpv

# Or on Arch Linux
sudo pacman -S zenity sqlite yt-dlp mpv
```

### File Locations
- **Application**: `~/git/ytmusic-alarm/ytmusic-alarm.sh`
- **Database**: `~/.config/hypr/ytmusic_alarms.db`
- **Logs**: `~/.config/hypr/ytmusic_alarm.log`
- **Downloads**: `~/Music/ytmusic-alarms/`

### System Integration
- **Desktop Entry**: `~/.local/share/applications/ytmusic-alarm.desktop`
- **Hyprland Keybinds**: Included in installation
- **Systemd Service**: Optional background daemon

## 🔧 **Troubleshooting**

### Common Issues

**Application won't start:**
```bash
# Check dependencies
command -v zenity && command -v sqlite3 && command -v yt-dlp && command -v mpv

# Test basic functionality
./ytmusic-alarm.sh test
```

**Music not playing:**
- Check internet connection
- Test YouTube Music access: `./ytmusic-alarm.sh search "test"`
- Verify volume settings in alarm and system

**Alarms not triggering:**
- Check daemon status
- Verify alarm times and days
- Check system logs

### Debug Mode
```bash
# Run with debug output
bash -x ytmusic-alarm.sh app

# Check specific functions
./ytmusic-alarm.sh status
./ytmusic-alarm.sh gui-status
```

## 🤝 **Contributing**

We love contributions! Here's how you can help:

### Feature Requests
- Open an issue with "[Feature Request]" in the title
- Describe the feature and why it would be useful

### Bug Reports
- Include steps to reproduce
- Add relevant log output
- Describe your system environment

### Code Contributions
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Areas Needing Help
- Additional music service integration
- Mobile app companion
- Cloud backup integration
- Advanced scheduling features
- Theme customization

## 📄 **License**

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

## 🙏 **Acknowledgments**

- **YouTube Music** for the music platform
- **Zenity** for the GUI framework
- **Hyprland** for the amazing desktop environment
- **All contributors** who help make this project better

## 📞 **Support**

- **Issues**: [GitHub Issues](https://github.com/snotacus/ytmusic-alarm/issues)
- **Documentation**: Check the [docs](docs/) folder
- **Examples**: See [examples](examples/) for common use cases

---

**⭐ If you find this project useful, please give it a star on GitHub!**

*Wake up happy with your favorite music!* 🎵☀️