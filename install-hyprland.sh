#!/bin/bash
# YouTube Music Alarm System - Hyprland Installation Script
# GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm

set -e

echo "🎵 YouTube Music Alarm System - Installation"
echo "============================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if running as root
if [[ $EUID -eq 0 ]]; then
    print_error "This script should not be run as root. Run as normal user."
    exit 1
fi

# Check Python version
print_status "Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
REQUIRED_VERSION="3.13.7"

if printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1 | grep -q "$REQUIRED_VERSION"; then
    print_success "Python version $PYTHON_VERSION meets requirement (3.13.7+)"
else
    print_warning "Python version $PYTHON_VERSION detected - requires 3.13.7+ for full Unicode support"
    print_warning "Some emojis and special characters may not display correctly"
    print_warning "Consider upgrading to Python 3.13.7+ for the best experience"
    echo ""
    read -p "Continue with current Python version? (y/N): " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_error "Installation cancelled. Please upgrade Python to 3.13.7+ first."
        exit 1
    fi
fi

# Detect package manager
if command -v apt >/dev/null 2>&1; then
    PKG_MANAGER="apt"
    INSTALL_CMD="sudo apt install -y"
elif command -v pacman >/dev/null 2>&1; then
    PKG_MANAGER="pacman"
    INSTALL_CMD="sudo pacman -S --noconfirm"
elif command -v dnf >/dev/null 2>&1; then
    PKG_MANAGER="dnf"
    INSTALL_CMD="sudo dnf install -y"
elif command -v zypper >/dev/null 2>&1; then
    PKG_MANAGER="zypper"
    INSTALL_CMD="sudo zypper install -y"
else
    print_error "Unsupported package manager. Please install dependencies manually."
    exit 1
fi

print_status "Detected package manager: $PKG_MANAGER"

# Install dependencies
print_status "Installing dependencies..."

case $PKG_MANAGER in
    "apt")
        $INSTALL_CMD python3-tk sqlite3 python3-pip
        sudo pip3 install yt-dlp
        $INSTALL_CMD mpv zenity
        ;;
    "pacman")
        $INSTALL_CMD tk sqlite yt-dlp mpv zenity
        ;;
    "dnf")
        $INSTALL_CMD python3-tkinter sqlite python3-pip
        sudo pip3 install yt-dlp
        $INSTALL_CMD mpv zenity
        ;;
    "zypper")
        $INSTALL_CMD python3-tk sqlite3 python3-pip
        sudo pip3 install yt-dlp
        $INSTALL_CMD mpv zenity
        ;;
esac

# Verify dependencies
print_status "Verifying dependencies..."

DEPENDENCIES=("sqlite3" "yt-dlp" "mpv")
MISSING_DEPS=()

for dep in "${DEPENDENCIES[@]}"; do
    if ! command -v "$dep" >/dev/null 2>&1; then
        MISSING_DEPS+=("$dep")
    fi
    
    # Special check for yt-dlp (might be in pip location)
    if [[ "$dep" == "yt-dlp" ]] && ! command -v "$dep" >/dev/null 2>&1; then
        if [[ -f "/usr/local/bin/yt-dlp" ]] || [[ -f "$HOME/.local/bin/yt-dlp" ]]; then
            continue
        else
            MISSING_DEPS+=("$dep")
        fi
    fi

    # Special check for sqlite3 (might be sqlite on some systems)
    if [[ "$dep" == "sqlite3" ]] && ! command -v "$dep" >/dev/null 2>&1; then
        if command -v "sqlite" >/dev/null 2>&1; then
            continue
        else
            MISSING_DEPS+=("$dep")
        fi
    fi

    # Special check for Tkinter (Python module)
    if [[ "$dep" == "tkinter" ]] && ! python3 -c "import tkinter" >/dev/null 2>&1; then
        MISSING_DEPS+=("$dep")
    fi
done

if [[ ${#MISSING_DEPS[@]} -gt 0 ]]; then
    print_error "Missing dependencies: ${MISSING_DEPS[*]}"
    print_error "Please install them manually and run this script again."
    exit 1
fi

print_success "All dependencies installed successfully!"

# Make main script executable
print_status "Setting up application..."
chmod +x "ytmusic-alarm.sh"
chmod +x "ytmusic-alarm-tk.py"

# Create necessary directories
mkdir -p "$HOME/.config/hypr" "$HOME/.cache/ytmusic-alarms" "$HOME/Music/ytmusic-alarms"

# Initialize database
print_status "Initializing database..."
sqlite3 "$HOME/.config/hypr/ytmusic_alarms.db" "
CREATE TABLE IF NOT EXISTS alarms (
    id INTEGER PRIMARY KEY,
    alarm_time TEXT NOT NULL,
    search_query TEXT,
    video_id TEXT,
    title TEXT,
    download_mode INTEGER DEFAULT 0,
    volume INTEGER DEFAULT 80,
    days TEXT DEFAULT 'mon,tue,wed,thu,fri,sat,sun',
    enabled INTEGER DEFAULT 1,
    snooze_until TEXT,
    snooze_duration INTEGER DEFAULT 0,
    is_snoozed INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS alarm_settings (
    id INTEGER PRIMARY KEY,
    default_snooze_duration INTEGER DEFAULT 10,
    snooze_resume_volume INTEGER DEFAULT 80,
    popup_enabled INTEGER DEFAULT 1
);

INSERT OR IGNORE INTO alarm_settings (id) VALUES (1);
"

# Create desktop entry
print_status "Creating desktop entry..."
DESKTOP_FILE="$HOME/.local/share/applications/ytmusic-alarm.desktop"

cat > "$DESKTOP_FILE" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=YouTube Music Alarm
Comment=Wake up to your favorite YouTube Music
Exec=$PWD/ytmusic-alarm.sh tk
Icon=alarm
Categories=AudioVideo;Audio;
Terminal=false
StartupNotify=true
EOF

# Create Hyprland keybinds configuration
print_status "Creating Hyprland keybinds configuration..."
HYPRLAND_CONF="$HOME/.config/hypr/hyprland.conf"
KEYBINDS_FILE="$PWD/hyprland-keybinds.conf"

cat > "$KEYBINDS_FILE" << 'EOF'
# YouTube Music Alarm System Keybinds
# Add these to your ~/.config/hypr/hyprland.conf

# Open alarm application (Tkinter GUI)
bind = , F12, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh tk

# Quick snooze (10 minutes)
bind = , F11, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10

# Stop current playback
bind = , F10, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop

# Show system status
bind = SUPER_SHIFT, A, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh status
EOF

# Create systemd service (optional)
print_status "Creating systemd service (optional)..."
SYSTEMD_DIR="$HOME/.config/systemd/user"
mkdir -p "$SYSTEMD_DIR"

cat > "$SYSTEMD_DIR/ytmusic-alarm.service" << EOF
[Unit]
Description=YouTube Music Alarm Daemon
After=network.target

[Service]
Type=simple
ExecStart=$PWD/ytmusic-alarm.sh start
Restart=on-failure
WorkingDirectory=$PWD

[Install]
WantedBy=default.target
EOF

# Test the installation
print_status "Testing installation..."
if ./ytmusic-alarm.sh > /dev/null 2>&1; then
    print_success "Application test passed!"
else
    print_warning "Application test had issues, but installation completed."
fi

# Display completion message
echo ""
echo "🎉 ${GREEN}Installation Completed Successfully!${NC}"
echo ""
echo "${BLUE}Next Steps:${NC}"
echo "1. Add the keybinds from 'hyprland-keybinds.conf' to your Hyprland config"
echo "2. Launch the application: ${GREEN}./ytmusic-alarm.sh tk${NC} (Tkinter GUI)"
echo "   Or use legacy GUI: ${GREEN}./ytmusic-alarm.sh app${NC} (Zenity GUI)"
echo "3. Or use the desktop entry: ${GREEN}ytmusic-alarm${NC}"
echo ""
echo "${YELLOW}Important Note:${NC}"
if printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1 | grep -q "$REQUIRED_VERSION"; then
    echo "✓ Python $PYTHON_VERSION supports full Unicode emoji display"
else
    echo "⚠ Python $PYTHON_VERSION detected - upgrade to 3.13.7+ for full Unicode support"
    echo "   Some emojis may show as squares or broken characters"
fi
echo ""
echo "${BLUE}Key Features:${NC}"
echo "• Tkinter desktop application interface"
echo "• Selectable alarm list with context menu"
echo "• YouTube Music integration (stream & download)"
echo "• Smart snooze system with customizable duration"
echo "• Always-on-top alarm popup"
echo "• Global settings management"
echo "• Hyprland optimized"
echo "• Real-time status updates"
echo ""
echo "${BLUE}File Locations:${NC}"
echo "• Application: ${GREEN}$PWD/ytmusic-alarm.sh${NC}"
echo "• Database: ${GREEN}$HOME/.config/hypr/ytmusic_alarms.db${NC}"
echo "• Logs: ${GREEN}$HOME/.config/hypr/ytmusic_alarm.log${NC}"
echo "• Downloads: ${GREEN}$HOME/Music/ytmusic-alarms/${NC}"
echo ""
echo "${YELLOW}Need help? Check the README.md or GitHub issues.${NC}"
echo ""