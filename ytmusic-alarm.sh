#!/bin/bash
# YouTube Music Alarm System - Tkinter Desktop Application
# GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm
# License: GPL v3

ALARM_DB="$HOME/.config/hypr/ytmusic_alarms.db"
LOG_FILE="$HOME/.config/hypr/ytmusic_alarm.log"
CACHE_DIR="$HOME/.cache/ytmusic-alarms"
DOWNLOAD_DIR="$HOME/Music/ytmusic-alarms"

# Create directories
mkdir -p "$CACHE_DIR" "$DOWNLOAD_DIR"

# Check if Python and Tkinter are available
check_tkinter() {
    if ! command -v python3 >/dev/null 2>&1; then
        echo "ERROR: python3 is not installed. Please install python3 to use the Tkinter GUI."
        return 1
    fi
    
    if ! python3 -c "import tkinter" >/dev/null 2>&1; then
        echo "ERROR: tkinter is not available. Please install python3-tk to use the Tkinter GUI."
        return 1
    fi
    
    return 0
}

# Main execution
case "${1:-}" in
    "app"|"tk"|"")
        echo "Starting Tkinter Desktop Application..."
        if check_tkinter; then
            python3 ytmusic-alarm-tk.py
        else
            echo "ERROR: Tkinter is not available. Please install python3-tk."
            exit 1
        fi
        ;;
    *)
        echo "🎵 YouTube Music Alarm System - Tkinter Desktop Application"
        echo "GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm"
        echo ""
        echo "Commands:"
        echo "  $0 app              # Tkinter Desktop Application (Recommended)"
        echo "  $0 tk               # Tkinter Desktop Application (Same as 'app')"
        echo "  $0                  # Tkinter Desktop Application (Default)"
        echo ""
        echo "Features:"
        echo "  • Tkinter desktop application interface"
        echo "  • Selectable alarm list with context menu"
        echo "  • YouTube Music integration (stream & download)"
        echo "  • Smart snooze system with customizable duration"
        echo "  • Always-on-top alarm popup"
        echo "  • Global settings management"
        echo "  • Real-time status display"
        echo "  • Hyprland optimized"
        echo ""
        echo "Installation: Run ./install-hyprland.sh"
        ;;
esac