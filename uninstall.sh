#!/bin/bash
# YouTube Music Alarm System - Uninstall Script
# GitHub: https://github.com/SnotacusNexus/Ytmusic-alarn
# License: GPL v3

echo "🎵 YouTube Music Alarm System - Uninstall"
echo "========================================"

# Check if running as root
if [[ $EUID -eq 0 ]]; then
   echo "ERROR: Do not run this script as root!"
   exit 1
fi

# Confirmation
zenity --question \
    --title="Uninstall YouTube Music Alarm" \
    --text="This will remove:
• Application files
• Database and logs
• Hyprland keybinds
• Desktop entry

Are you sure you want to continue?" \
    --width=400

if [[ $? -ne 0 ]]; then
    echo "Uninstall cancelled."
    exit 0
fi

# Remove application files
APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "Removing application files from: $APP_DIR"

# Remove desktop entry
if [[ -f "$HOME/.local/share/applications/ytmusic-alarm.desktop" ]]; then
    rm "$HOME/.local/share/applications/ytmusic-alarm.desktop"
    echo "✓ Removed desktop entry"
fi

# Remove Hyprland keybinds (backup original config)
HYPRLAND_CONFIG="$HOME/.config/hypr/hyprland.conf"
if [[ -f "$HYPRLAND_CONFIG" ]]; then
    # Create backup
    cp "$HYPRLAND_CONFIG" "$HYPRLAND_CONFIG.backup-$(date +%s)"
    
    # Remove ytmusic-alarm keybinds
    sed -i '/# YouTube Music Alarm keybinds/,/bind = , F10/d' "$HYPRLAND_CONFIG"
    echo "✓ Removed Hyprland keybinds"
fi

# Ask about removing data files
zenity --question \
    --title="Remove Data Files" \
    --text="Do you also want to remove:
• Alarm database
• Log files
• Downloaded music
• Cache files

This will delete all your alarms and settings!" \
    --width=400

if [[ $? -eq 0 ]]; then
    # Remove data files
    if [[ -f "$HOME/.config/hypr/ytmusic_alarms.db" ]]; then
        rm "$HOME/.config/hypr/ytmusic_alarms.db"
        echo "✓ Removed alarm database"
    fi
    
    if [[ -f "$HOME/.config/hypr/ytmusic_alarm.log" ]]; then
        rm "$HOME/.config/hypr/ytmusic_alarm.log"
        echo "✓ Removed log file"
    fi
    
    if [[ -d "$HOME/.cache/ytmusic-alarms" ]]; then
        rm -rf "$HOME/.cache/ytmusic-alarms"
        echo "✓ Removed cache directory"
    fi
    
    if [[ -d "$HOME/Music/ytmusic-alarms" ]]; then
        rm -rf "$HOME/Music/ytmusic-alarms"
        echo "✓ Removed downloaded music"
    fi
else
    echo "⚠ Data files preserved"
fi

# Final message
zenity --info \
    --title="Uninstall Complete" \
    --text="YouTube Music Alarm System has been uninstalled.

Application files removed from:
$APP_DIR

Note: You may need to restart Hyprland for keybind changes to take effect." \
    --width=500

echo ""
echo "🎵 Uninstall complete!"
echo "Note: You may need to restart Hyprland for keybind changes to take effect."