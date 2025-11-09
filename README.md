# 🎵 YouTube Music Alarm System

> **Wake up to your favorite YouTube Music with a beautiful, feature-rich desktop alarm application**

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Platform: Linux](https://img.shields.io/badge/Platform-Linux-orange.svg)](https://github.com/snotacus/ytmusic-alarm)
[![Hyprland](https://img.shields.io/badge/Desktop-Hyprland-purple.svg)](https://hyprland.org)
[![Python 3.13.7+](https://img.shields.io/badge/Python-3.13.7+-blue.svg)](https://www.python.org/downloads/)

A powerful, feature-packed alarm system that integrates with YouTube Music to wake you up with your favorite songs. Built specifically for modern Linux desktops with full Hyprland support.

## 🐍 **Python 3.13.7+ Required**

**This application requires Python 3.13.7 or newer for full Unicode emoji support in the Tkinter GUI.**

- **Why Python 3.13.7?** - This version includes critical Unicode improvements in Tkinter that enable proper rendering of emojis and special characters
- **Older versions** may display broken characters, squares, or missing icons instead of emojis
- **Check your version**: `python3 --version`
- **Install Python 3.13.7**: See [installation instructions](#installation) below

## 🚀 **Why This Alarm System Rocks**

### 🎨 **Beautiful Desktop Application with System Tray**

- **Tkinter GUI** - Full desktop application experience with native widgets
- **System Tray Integration** - Minimize to tray, background operation
- **Background Daemon** - Continuous alarm checking independent of GUI
- **Selectable alarm list** - Click any alarm to select it
- **Context-aware buttons** - Actions appear when alarms are selected
- **Real-time status display** - See what's playing and snooze status
- **Modern interface** - Clean, professional desktop application

### ⏰ **Advanced Alarm Features**

- **YouTube Music Integration** - Stream or download your favorite songs
- **Smart Snooze System** - Customizable durations with resume volume
- **Always-on-top Popup** - Can't miss alarm notifications
- **Day-based Scheduling** - Set different alarms for different days
- **Volume Control** - Set perfect wake-up volume levels

### 🛠️ **Technical Excellence**

- **SQLite Database** - Reliable alarm storage and management
- **Tkinter GUI** - Native Python desktop interface
- **Hyprland Optimized** - Perfect integration with modern Wayland
- **Systemd Ready** - Optional background daemon operation
- **Python-based** - Cross-platform compatibility

## 📸 **Screenshots**

### Main Application Interface

![Main Interface](screenshots/main-interface.png)
*Clean, professional Tkinter desktop application with selectable alarms and real-time status*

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

- **Application Feel**: Native Tkinter desktop application
- **Visual Feedback**: Clear selection indicators and status
- **Error Handling**: Helpful error messages and validation
- **Quick Actions**: Fast access to common functions
- **Responsive Interface**: Smooth, responsive GUI interactions

## 🚀 **Quick Start**

### System Requirements

- **Python 3.13.7 or newer** - Required for full Unicode emoji support in Tkinter GUI
- **Linux desktop environment** - Optimized for Hyprland, works with others
- **System fonts with Unicode support** - For proper emoji display
- **Internet connection** - For YouTube Music streaming

### Installation

**1. Verify Python Version**
```bash
python3 --version
```
If not Python 3.13.7+, install it first (see [Python Installation](#python-3137-installation) below.

**2. Install the Application**
```bash
# Clone the repository
git clone https://github.com/snotacus/ytmusic-alarm.git
cd ytmusic-alarm

# Run the installation script
./install-hyprland.sh
```

### First Alarm Setup

```bash
# Launch the application (Tkinter GUI)
./ytmusic-alarm.sh app

# Or use CLI to add your first alarm
./ytmusic-alarm.sh add 07:30 "morning energy music" 0 mon-fri 70
```

## 📋 **Usage**

### Desktop Application

```bash
# Tkinter GUI (Recommended)
./ytmusic-alarm.sh app

# Start in System Tray (minimized)
./ytmusic-alarm.sh tray

# Alternative command (same as 'app')
./ytmusic-alarm.sh tk
```

**Tkinter Interface Features:**

- **Native Desktop App**: Full Tkinter GUI with modern interface
- **Alarm List**: Shows all configured alarms with status
- **Selection**: Click any alarm to select it
- **Actions**: Edit, Delete, Toggle, Test buttons appear when alarm selected
- **Real-time Status**: Live system status updates
- **Responsive Design**: Smooth, native desktop experience
- **Dark Mode Support**: Modern dark theme for comfortable viewing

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
./ytmusic-alarm.sh daemon-start     # Start background daemon
./ytmusic-alarm.sh daemon-stop      # Stop background daemon
./ytmusic-alarm.sh daemon-status    # Check daemon status
./ytmusic-alarm.sh daemon-restart   # Restart daemon
./ytmusic-alarm.sh status           # System status
./ytmusic-alarm.sh tray             # Start in system tray
```

### Hyprland Keybinds

Add to your `~/.config/hypr/hyprland.conf`:

```ini
# YouTube Music Alarm keybinds
bind = , F12, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh tk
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
# Required packages for Tkinter GUI
sudo apt install python3-tk sqlite3 yt-dlp mpv

# Or on Arch Linux
sudo pacman -S tk sqlite yt-dlp mpv
```

## 🐍 **Python 3.13.7 Installation**

### Why Python 3.13.7+ is Required

The Tkinter GUI extensively uses Unicode emojis and special characters for visual appeal. Python 3.13.7 includes critical Unicode improvements in Tkinter that enable:

- ✅ **Full emoji support** - All emojis display correctly
- ✅ **Special characters** - Unicode symbols render properly
- ✅ **Visual consistency** - No broken characters or squares
- ✅ **Modern interface** - Professional desktop application appearance

### Installing Python 3.13.7

#### Ubuntu/Debian
```bash
# Add deadsnakes PPA for newer Python versions
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.13 python3.13-tk

# Set as default (optional)
sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.13 1
```

#### Arch Linux
```bash
# Install from AUR
yay -S python313
# Or build from source
sudo pacman -S python-tk
```

#### From Source
```bash
# Download and compile Python 3.13.7
wget https://www.python.org/ftp/python/3.13.7/Python-3.13.7.tgz
tar -xf Python-3.13.7.tgz
cd Python-3.13.7
./configure --enable-optimizations
make -j$(nproc)
sudo make altinstall
```

#### Verify Installation
```bash
python3.13 --version
# Should output: Python 3.13.7
python3.13 -c "import tkinter; print('Tkinter Unicode support: ✓')"
```

### Troubleshooting Unicode Display

If you see squares or broken characters instead of emojis:

1. **Check Python version**: `python3 --version`
2. **Verify Tkinter**: `python3 -c "import tkinter; print('Tkinter available')"`
3. **Install system fonts**: `sudo apt install fonts-noto-color-emoji`
4. **Restart application** after Python upgrade

**Note:** Python 3.13.7+ is required for full Unicode emoji support in the Tkinter interface. Earlier versions may display broken characters, squares, or missing icons instead of emojis.

### File Locations

- **Application**: `~/git/ytmusic-alarm/ytmusic-alarm.sh`
- **Database**: `~/.config/hypr/ytmusic_alarms.db`
- **Logs**: `~/.config/hypr/ytmusic_alarm.log`
- **Downloads**: `~/Music/ytmusic-alarms/`

### System Integration

- **Desktop Entry**: `~/.local/share/applications/ytmusic-alarm.desktop`
- **Hyprland Keybinds**: Included in installation
- **System Tray Integration**: Minimize to tray, background operation
- **Background Daemon**: Continuous alarm checking independent of GUI
- **Python Application**: `ytmusic-alarm-tk.py` - Tkinter GUI with system tray
- **Bash Script**: `ytmusic-alarm.sh` - CLI, daemon management, and system tray

## 🔧 **Troubleshooting**

### Common Issues

**Application won't start:**

```bash
# Check Tkinter dependencies
python3 -c "import tkinter" && command -v sqlite3 && command -v yt-dlp && command -v mpv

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
./ytmusic-alarm.sh daemon-status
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
- **Tkinter** for the modern GUI framework
- **Hyprland** for the amazing desktop environment
- **All contributors** who help make this project better

## 📞 **Support**

- **Issues**: [GitHub Issues](https://github.com/snotacus/ytmusic-alarm/issues)
- **Documentation**: Check the [docs](docs/) folder
- **Examples**: See [examples](examples/) for common use cases

---

**⭐ If you find this project useful, please give it a star on GitHub!**

*Wake up happy with your favorite music!* 🎵☀️
