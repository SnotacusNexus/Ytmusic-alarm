#!/bin/bash
# YouTube Music Alarm System - Tkinter Desktop Application with System Tray
# GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm
# License: GPL v3

ALARM_DB="$HOME/.config/hypr/ytmusic_alarms.db"
LOG_FILE="$HOME/.config/hypr/ytmusic_alarm.log"
CACHE_DIR="$HOME/.cache/ytmusic-alarms"
DOWNLOAD_DIR="$HOME/Music/ytmusic-alarms"
DAEMON_PID_FILE="$CACHE_DIR/alarm_daemon.pid"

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

# Check if daemon is running
is_daemon_running() {
    if [[ -f "$DAEMON_PID_FILE" ]]; then
        local pid
        pid=$(cat "$DAEMON_PID_FILE" 2>/dev/null)
        if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
            return 0
        else
            # Clean up stale PID file
            rm -f "$DAEMON_PID_FILE"
        fi
    fi
    return 1
}

# Start alarm daemon
start_daemon() {
    if is_daemon_running; then
        echo "Alarm daemon is already running (PID: $(cat "$DAEMON_PID_FILE"))"
        return 0
    fi
    
    echo "Starting alarm daemon..."
    python3 alarm_daemon.py &
    local daemon_pid=$!
    
    # Wait a moment for PID file to be created
    sleep 2
    
    if is_daemon_running; then
        echo "✓ Alarm daemon started successfully (PID: $(cat "$DAEMON_PID_FILE"))"
    else
        echo "✗ Failed to start alarm daemon"
        return 1
    fi
}

# Stop alarm daemon
stop_daemon() {
    if is_daemon_running; then
        local pid
        pid=$(cat "$DAEMON_PID_FILE")
        echo "Stopping alarm daemon (PID: $pid)..."
        kill "$pid"
        
        # Wait for process to stop
        for i in {1..10}; do
            if ! kill -0 "$pid" 2>/dev/null; then
                rm -f "$DAEMON_PID_FILE"
                echo "✓ Alarm daemon stopped successfully"
                return 0
            fi
            sleep 1
        done
        
        # Force kill if still running
        kill -9 "$pid" 2>/dev/null
        rm -f "$DAEMON_PID_FILE"
        echo "✓ Alarm daemon force stopped"
    else
        echo "Alarm daemon is not running"
    fi
}

# Show daemon status
daemon_status() {
    if is_daemon_running; then
        echo "✓ Alarm daemon is running (PID: $(cat "$DAEMON_PID_FILE"))"
        return 0
    else
        echo "✗ Alarm daemon is not running"
        return 1
    fi
}

# Check system tray dependencies
check_system_tray() {
    if ! python3 -c "import pystray" 2>/dev/null; then
        echo "WARNING: pystray not available. System tray features will be disabled."
        echo "Install with: pip install pystray Pillow"
        return 1
    fi
    if ! python3 -c "from PIL import Image" 2>/dev/null; then
        echo "WARNING: Pillow not available. System tray features will be disabled."
        echo "Install with: pip install pystray Pillow"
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
    "tray"|"system-tray")
        echo "Starting Tkinter Application in System Tray..."
        if check_tkinter && check_system_tray; then
            python3 ytmusic-alarm-tk.py --tray
        else
            echo "Starting without system tray support..."
            python3 ytmusic-alarm-tk.py
        fi
        ;;
    "daemon-start")
        start_daemon
        ;;
    "daemon-stop")
        stop_daemon
        ;;
    "daemon-status")
        daemon_status
        ;;
    "daemon-restart")
        stop_daemon
        sleep 2
        start_daemon
        ;;
    "status")
        daemon_status
        ;;
    *)
        echo "🎵 YouTube Music Alarm System - Desktop Application with System Tray"
        echo "GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm"
        echo ""
        echo "Commands:"
        echo "  $0 app              # Tkinter Desktop Application (Recommended)"
        echo "  $0 tk               # Tkinter Desktop Application (Same as 'app')"
        echo "  $0 tray             # Start in system tray (minimized)"
        echo "  $0                  # Tkinter Desktop Application (Default)"
        echo ""
        echo "Daemon Management:"
        echo "  $0 daemon-start     # Start background alarm daemon"
        echo "  $0 daemon-stop      # Stop background alarm daemon"
        echo "  $0 daemon-status    # Check daemon status"
        echo "  $0 daemon-restart   # Restart daemon"
        echo "  $0 status           # Check system status"
        echo ""
        echo "Features:"
        echo "  • Tkinter desktop application with system tray"
        echo "  • Background daemon for continuous alarm checking"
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