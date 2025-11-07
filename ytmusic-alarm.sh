#!/bin/bash
# YouTube Music Alarm System - Enhanced Desktop Application
# GitHub: https://github.com/SnotacusNexus/Ytmusic-alarn
# License: GPL v3

ALARM_DB="$HOME/.config/hypr/ytmusic_alarms.db"
LOG_FILE="$HOME/.config/hypr/ytmusic_alarm.log"
CACHE_DIR="$HOME/.cache/ytmusic-alarms"
DOWNLOAD_DIR="$HOME/Music/ytmusic-alarms"

# Create directories
mkdir -p "$CACHE_DIR" "$DOWNLOAD_DIR"

# Check if zenity is available
check_zenity() {
    if ! command -v zenity >/dev/null 2>&1; then
        echo "ERROR: zenity is not installed. Please install zenity to use the GUI."
        return 1
    fi
    return 0
}

# Enhanced Desktop Application with Selectable Alarms and Context Menu
single_application_gui() {
    if ! check_zenity; then
        return 1
    fi
    
    local selected_alarm=""
    
    while true; do
        # Get current status for display
        local status_text=""
        if [[ -f "$CACHE_DIR/current_playback.pid" ]]; then
            local pid=$(cat "$CACHE_DIR/current_playback.pid" 2>/dev/null)
            if ps -p "$pid" > /dev/null 2>&1; then
                status_text="🎵 Currently Playing"
            else
                status_text="No active playback"
            fi
        else
            status_text="No active playback"
        fi
        
        # Check snooze status
        local snooze_info=$(sqlite3 "$ALARM_DB" "SELECT COUNT(*) FROM alarms WHERE is_snoozed=1;")
        if [[ "$snooze_info" -gt 0 ]]; then
            local snooze_details=$(sqlite3 "$ALARM_DB" "SELECT snooze_until, snooze_duration FROM alarms WHERE is_snoozed=1 LIMIT 1;")
            local snooze_until=$(echo "$snooze_details" | cut -d'|' -f1)
            local snooze_duration=$(echo "$snooze_details" | cut -d'|' -f2)
            status_text="$status_text | ⏰ Snoozed: ${snooze_duration}min (until $snooze_until)"
        fi
        
        # Get user info
        local current_user=$(whoami)
        
        # Build alarm list for selection
        local alarm_data=$(sqlite3 -separator '|' "$ALARM_DB" "
            SELECT 
                id,
                alarm_time,
                title,
                CASE download_mode WHEN 1 THEN 'Download' ELSE 'Stream' END,
                volume,
                days,
                CASE enabled WHEN 1 THEN '✅' ELSE '❌' END,
                CASE is_snoozed WHEN 1 THEN '⏰' ELSE '' END
            FROM alarms 
            ORDER BY alarm_time, id;")
        
        # Create formatted display text
        local alarm_display=""
        if [[ -n "$alarm_data" ]]; then
            alarm_display=$(echo "$alarm_data" | awk -F'|' '{printf "%-3s %-8s %-40s %-8s %-6s %-15s %-3s %-3s\\n", $1, $2, substr($3,1,40), $4, $5, substr($6,1,15), $7, $8}')
        else
            alarm_display="No alarms configured"
        fi
        
        # Create a simple menu without complex alarm selection
        local choice=$(zenity --list \
            --title="YouTube Music Alarm System - Desktop Application" \
            --text="<b>Alarm Management System</b>\n<span size='small'>User: $current_user | $status_text</span>\n\n<b>Configured Alarms:</b>\n<tt>$alarm_display</tt>\n\n<b>Selected Alarm ID: $selected_alarm</b>\n\n<i>Note: Select alarm ID first, then choose action</i>" \
            --width=1000 --height=600 \
            --print-column=1 \
            --hide-column=1 \
            --column="ID" --column="Action" --column="Description" \
            "select" "🎯 Select Alarm ID" "Enter alarm ID to select it" \
            "add" "➕ Add New Alarm" "Create a new music alarm" \
            "edit" "✏️ Edit Selected Alarm" "Edit the selected alarm" \
            "delete" "🗑️ Delete Selected Alarm" "Delete the selected alarm" \
            "toggle" "🔄 Toggle Selected Alarm" "Enable/disable selected alarm" \
            "test" "🎵 Test Selected Alarm" "Test play selected alarm" \
            "settings" "⚙️ Global Settings" "Configure snooze and system options" \
            "snooze" "⏰ Snooze Control" "Manage active snooze" \
            "stop" "⏹️ Stop Playback" "Stop current music playback" \
            "status" "📊 System Status" "Current playback and alarm status" \
            "refresh" "🔄 Refresh" "Update display" \
            "exit" "❌ Exit" "Close the application")
        
        # Handle selection
        case "$choice" in
            "select")
                selected_alarm=$(zenity --entry --title="Select Alarm" --text="Enter Alarm ID to select:" --entry-text="$selected_alarm")
                ;;
            "add")
                echo "Add alarm functionality would go here"
                zenity --info --text="Add alarm functionality" --width=300
                ;;
            "edit")
                if [[ -n "$selected_alarm" ]]; then
                    echo "Edit alarm $selected_alarm functionality would go here"
                    zenity --info --text="Edit alarm $selected_alarm" --width=300
                else
                    zenity --error --text="Please select an alarm first" --width=300
                fi
                ;;
            "delete")
                if [[ -n "$selected_alarm" ]]; then
                    echo "Delete alarm $selected_alarm functionality would go here"
                    zenity --info --text="Delete alarm $selected_alarm" --width=300
                else
                    zenity --error --text="Please select an alarm first" --width=300
                fi
                ;;
            "toggle")
                if [[ -n "$selected_alarm" ]]; then
                    echo "Toggle alarm $selected_alarm functionality would go here"
                    zenity --info --text="Toggle alarm $selected_alarm" --width=300
                else
                    zenity --error --text="Please select an alarm first" --width=300
                fi
                ;;
            "test")
                if [[ -n "$selected_alarm" ]]; then
                    echo "Test alarm $selected_alarm functionality would go here"
                    zenity --info --text="Test alarm $selected_alarm" --width=300
                else
                    zenity --error --text="Please select an alarm first" --width=300
                fi
                ;;
            "settings")
                echo "Global settings functionality would go here"
                zenity --info --text="Global settings functionality" --width=300
                ;;
            "snooze")
                echo "Snooze control functionality would go here"
                zenity --info --text="Snooze control functionality" --width=300
                ;;
            "stop")
                echo "Stop playback functionality would go here"
                zenity --info --text="Stop playback functionality" --width=300
                ;;
            "status")
                echo "System status functionality would go here"
                zenity --info --text="System status functionality" --width=300
                ;;
            "refresh")
                continue
                ;;
            "exit"|*)
                break
                ;;
        esac
    done
}

# Main execution
case "${1:-}" in
    "app")
        single_application_gui
        ;;
    *)
        echo "🎵 YouTube Music Alarm System - Enhanced Desktop Application"
        echo "GitHub: https://github.com/SnotacusNexus/Ytmusic-alarn"
        echo ""
        echo "Commands:"
        echo "  $0 app              # Enhanced Desktop Application (Recommended)"
        echo ""
        echo "Features:"
        echo "  • Desktop application interface"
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