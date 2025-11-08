# 🚀 YouTube Music Alarm - Tkinter Desktop Application

## Overview

The YouTube Music Alarm System now features a comprehensive Tkinter desktop application as the primary interface, providing a modern, professional user experience with dark mode support.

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

## What's Available

### Tkinter Desktop Application (`./ytmusic-alarm.sh app`)

- **Native desktop application** with proper window management
- **Real-time status updates** every 5 seconds
- **Responsive interface** with smooth interactions
- **Modern widget design** with better visual feedback
- **Enhanced error handling** with detailed messages
- **Dark mode support** for comfortable viewing
- **Professional interface** with clean, modern design

## Getting Started

### Launch Commands

**Primary Command:**

```bash
./ytmusic-alarm.sh app
```

**Alternative Command:**

```bash
./ytmusic-alarm.sh tk
```

### Hyprland Keybinds

**Add to your `~/.config/hypr/hyprland.conf`:**

```ini
# YouTube Music Alarm keybinds
bind = , F12, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh app
bind = , F11, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10
bind = , F10, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop
```

### Desktop Entry

The desktop entry automatically uses the Tkinter GUI for the best user experience.

## New Tkinter Features

### Enhanced User Experience

- **Real-time Status**: Live updates of playback and snooze status
- **Better Selection**: Clear visual indicators for selected alarms
- **Responsive Buttons**: Immediate feedback on user actions
- **Professional Interface**: Native desktop application feel

### Improved Functionality

- **Auto-refresh**: Alarm list updates automatically
- **Better Error Handling**: Detailed error messages with suggestions
- **Test Query**: Built-in music query testing
- **Status Thread**: Background status monitoring

### Technical Improvements

- **Python-based**: Cross-platform compatibility
- **Native Widgets**: Better integration with desktop environment
- **Threading Support**: Non-blocking operations
- **Modern Architecture**: Clean, maintainable codebase

## Features

### Core Functionality

- **Database Schema**: Reliable alarm storage and management
- **CLI Commands**: Full command-line functionality
- **Music Playback**: Core alarm triggering system
- **Snooze System**: Smart snooze functionality

### Enhanced Experience

- **GUI Performance**: Fast, responsive interface
- **User Experience**: Better visual feedback and navigation
- **Error Recovery**: Robust error handling
- **Status Monitoring**: Real-time system status
- **Dark Mode**: Modern dark theme support

## Troubleshooting

### Common Issues

#### Tkinter Not Available

```bash
# Install Tkinter dependencies
sudo apt install python3-tk
# or
sudo pacman -S tk
```

#### Unicode Display Issues

If emojis show as squares or broken characters:

```bash
# Check Python version
python3 --version

# Install Python 3.13.7+ for Unicode support
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.13 python3.13-tk

# Install Unicode fonts
sudo apt install fonts-noto-color-emoji
```

#### Application Won't Start

```bash
# Check Tkinter installation
python3 -c "import tkinter; print('Tkinter available')"

# Check dependencies
python3 -c "import tkinter" && command -v sqlite3 && command -v yt-dlp && command -v mpv
```

#### Missing Dependencies

```bash
# Re-run installation
./install-hyprland.sh
```

### Performance Notes

- **Tkinter GUI**: Modern desktop application experience
- **Memory Usage**: Efficient resource utilization
- **Startup Time**: Fast application launch
- **Responsive Design**: Smooth user interactions

## Testing the Application

### Verify Installation

```bash
# Test Tkinter GUI
./ytmusic-alarm.sh app

# Test CLI functionality
./ytmusic-alarm.sh status
```

### Check Alarm Data

```bash
# Verify alarm database
sqlite3 ~/.config/hypr/ytmusic_alarms.db "SELECT COUNT(*) FROM alarms;"
```

## Development Features

### Enhanced Testing

The new Tkinter application includes improved testing capabilities:

- **Real-time Output**: See function calls and system interactions
- **Debug Mode**: Enhanced logging and error reporting
- **Status Monitoring**: Live system status during testing
- **Error Tracking**: Detailed error messages with context

### Testing Interface

When testing alarms, you can now see:

- **Function execution** in real-time
- **System interactions** with stdout/stderr
- **Database operations** and their results
- **Music playback** status and errors

## Future Development

The Tkinter GUI provides a foundation for future enhancements:

- **Dark Mode**: System theme integration
- **Custom Themes**: User interface customization
- **Plugin System**: Extensible functionality
- **Mobile Companion**: Potential for mobile app integration

## Need Help?

- **Documentation**: Check the [user guide](user-guide.md)
- **Issues**: [GitHub Issues](https://github.com/SnotacusNexus/Ytmusic-alarm/issues)
- **Community**: Project discussions and support

---

**Enjoy the enhanced desktop experience with the new Tkinter GUI!** 🎵✨
