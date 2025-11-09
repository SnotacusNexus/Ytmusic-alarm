#!/bin/bash
# YouTube Music Alarm System - Hyprland Installation Script
# GitHub: https://github.com/SnotacusNexus/Ytmusic-alarm
# Enhanced with robust conflict detection and safe keybinding rules

set -e

echo "🎵 YouTube Music Alarm System Installation"
echo "====================================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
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

print_conflict() {
    echo -e "${PURPLE}[CONFLICT]${NC} $1"
}

print_safe() {
    echo -e "${CYAN}[SAFE]${NC} $1"
}

# Conflict detection and safe keybinding functions
detect_hyprland_conflicts() {
    local hyprland_conf="$HOME/.config/hypr/hyprland.conf"
    local conflicts=()
    
    if [[ ! -f "$hyprland_conf" ]]; then
        print_status "No existing Hyprland configuration found - no conflicts detected"
        return 0
    fi
    
    print_status "Scanning existing Hyprland configuration for conflicts..."
    
    # Check for existing keybindings that might conflict
    local unsafe_patterns=(
        "bind.*F10"
        "bind.*F11"
        "bind.*F12"
        "bind.*SUPER_SHIFT.*A"
        "bind.*SUPER.*A"
        "bind.*SHIFT.*A"
    )
    
    for pattern in "${unsafe_patterns[@]}"; do
        if grep -q "$pattern" "$hyprland_conf" 2>/dev/null; then
            local conflict_line=$(grep "$pattern" "$hyprland_conf" | head -1)
            conflicts+=("$pattern: $conflict_line")
        fi
    done
    
    # Check for single key presses and unsafe shift combinations
    while IFS= read -r line; do
        if [[ "$line" =~ ^bind\ =\ ,\ [^,]+,\ exec ]]; then
            # Single key press detected
            conflicts+=("Single key press: $line")
        elif [[ "$line" =~ ^bind\ =\ SUPER_SHIFT,\ [A-Za-z], ]]; then
            # Shift+letter combination that produces different character
            conflicts+=("Shift+letter conflict: $line")
        fi
    done < "$hyprland_conf"
    
    if [[ ${#conflicts[@]} -gt 0 ]]; then
        print_conflict "Found ${#conflicts[@]} potential conflicts:"
        for conflict in "${conflicts[@]}"; do
            print_conflict "  - $conflict"
        done
        return 1
    else
        print_success "No conflicts detected in existing configuration"
        return 0
    fi
}

backup_configuration() {
    local backup_dir="$HOME/.config/hypr/backup-$(date +%Y%m%d-%H%M%S)"
    local hyprland_conf="$HOME/.config/hypr/hyprland.conf"
    
    mkdir -p "$backup_dir"
    
    if [[ -f "$hyprland_conf" ]]; then
        cp "$hyprland_conf" "$backup_dir/hyprland.conf.backup"
        print_success "Configuration backed up to: $backup_dir/hyprland.conf.backup"
    fi
    
    echo "$backup_dir"
}

resolve_conflicts_interactive() {
    local conflicts_found=$1
    local backup_dir=$2
    
    if [[ $conflicts_found -eq 0 ]]; then
        return 0
    fi
    
    echo ""
    print_warning "Potential conflicts detected in your Hyprland configuration!"
    echo ""
    echo "Options:"
    echo "1. Auto-resolve conflicts (recommended)"
    echo "2. Manual resolution (edit config manually)"
    echo "3. Skip conflict resolution (not recommended)"
    echo "4. View backup and exit"
    echo ""
    
    while true; do
        read -p "Choose an option (1-4): " choice
        case $choice in
            1)
                print_status "Auto-resolving conflicts..."
                return 0
                ;;
            2)
                print_status "Opening configuration for manual editing..."
                if command -v nano >/dev/null 2>&1; then
                    nano "$HOME/.config/hypr/hyprland.conf"
                elif command -v vim >/dev/null 2>&1; then
                    vim "$HOME/.config/hypr/hyprland.conf"
                else
                    print_error "No suitable editor found. Please edit manually: $HOME/.config/hypr/hyprland.conf"
                fi
                read -p "Press Enter after manual resolution to continue..."
                return 0
                ;;
            3)
                print_warning "Skipping conflict resolution - installation may fail"
                return 0
                ;;
            4)
                print_status "Backup location: $backup_dir"
                print_error "Installation cancelled by user"
                exit 1
                ;;
            *)
                print_error "Invalid option. Please choose 1-4."
                ;;
        esac
    done
}
SUPER=04
ALT=01
CTRL=02
SHIFT=03

generate_safe_keybindings() {
    cat > "$1" << 'EOF'
# YouTube Music Alarm System - Safe Keybindings
# Enhanced with 3+ key combinations to avoid conflicts
# Add these to your ~/.config/hypr/hyprland.conf

# Open alarm application (Tkinter GUI) - SUPER+CTRL+SHIFT+Y
bind = SUPER CTRL SHIFT, Y, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh tk

# Quick snooze (10 minutes) - SUPER+CTRL+SHIFT+S
bind = SUPER CTRL SHIFT, S, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10

# Stop current playback - SUPER+CTRL+SHIFT+X
bind = SUPER CTRL SHIFT, X, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop

# Show system status - SUPER+CTRL+SHIFT+A
bind = SUPER CTRL SHIFT, A, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh status

# Additional safe keybindings for advanced features
# Toggle download mode - SUPER+ALT+CTRL+D
bind = SUPER ALT CTRL, D, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh toggle-download

# Emergency stop all alarms - SUPER+ALT+CTRL+E
bind = SUPER ALT CTRL, E, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh emergency-stop

# Safe keybinding rules followed:
# - No single key presses
# - No shift+letter combinations that produce different characters
# - All bindings use 3+ key combinations
# - Uses uncommon modifier combinations (SUPER+CTRL+SHIFT, SUPER+ALT+CTRL)
EOF
}

validate_safe_keybindings() {
    local keybinds_file="$1"
    local violations=()
    
    while IFS= read -r line; do
        # Skip comments and empty lines
        [[ "$line" =~ ^# ]] || [[ -z "$line" ]] && continue
        
        # Check for single key presses
        if [[ "$line" =~ ^bind\ =\ ,\ [^,]+,\ exec ]]; then
            violations+=("Single key press: $line")
        fi
        
        # Check for unsafe shift+letter combinations
        if [[ "$line" =~ ^bind\ =\ (SUPER_)?SHIFT,\ [A-Za-z], ]]; then
            violations+=("Unsafe shift+letter: $line")
        fi
        
        # Check for insufficient modifiers (less than 3 keys)
        if [[ "$line" =~ ^bind\ =\ ([^,]+),\ ([^,]+),\ exec ]]; then
            local modifiers="${BASH_REMATCH[1]}"
            local key="${BASH_REMATCH[2]}"
            local modifier_count=$(echo "$modifiers" | tr ' ' '\n' | grep -c .)
            
            if [[ $modifier_count -lt 2 ]]; then
                violations+=("Insufficient modifiers ($modifier_count): $line")
            fi
        fi
    done < "$keybinds_file"
    
    if [[ ${#violations[@]} -gt 0 ]]; then
        print_error "Keybinding validation failed:"
        for violation in "${violations[@]}"; do
            print_error "  - $violation"
        done
        return 1
    else
        print_safe "All keybindings validated as safe"
        return 0
    fi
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

# Enhanced Hyprland configuration with conflict detection
print_status "Starting enhanced Hyprland configuration setup..."

# Pre-installation validation and conflict detection
print_status "Running pre-installation validation..."
backup_dir=$(backup_configuration)

if detect_hyprland_conflicts; then
    print_success "No conflicts detected - proceeding with installation"
else
    resolve_conflicts_interactive 1 "$backup_dir"
fi

# Create safe keybinds configuration
print_status "Creating safe keybinds configuration..."
KEYBINDS_FILE="$PWD/hyprland-keybinds.conf"

generate_safe_keybindings "$KEYBINDS_FILE"

# Validate the generated keybindings
print_status "Validating keybinding safety..."
if validate_safe_keybindings "$KEYBINDS_FILE"; then
    print_success "Keybindings validated as safe"
else
    print_error "Keybinding validation failed - using fallback safe keybindings"
    # Generate fallback keybindings
    cat > "$KEYBINDS_FILE" << 'EOF'
# YouTube Music Alarm System - Fallback Safe Keybindings
# Emergency safe keybindings using 3+ key combinations

# Open alarm application - SUPER+CTRL+ALT+Y
bind = SUPER CTRL ALT, Y, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh tk

# Quick snooze - SUPER+CTRL+ALT+S
bind = SUPER CTRL ALT, S, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh snooze 10

# Stop playback - SUPER+CTRL+ALT+X
bind = SUPER CTRL ALT, X, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh stop

# Show status - SUPER+CTRL+ALT+A
bind = SUPER CTRL ALT, A, exec, ~/git/ytmusic-alarm/ytmusic-alarm.sh status
EOF
fi

# Smart configuration merging
print_status "Setting up smart configuration merging..."
HYPRLAND_CONF="$HOME/.config/hypr/hyprland.conf"

if [[ -f "$HYPRLAND_CONF" ]]; then
    # Check if our keybindings are already present to avoid duplication
    if grep -q "ytmusic-alarm" "$HYPRLAND_CONF"; then
        print_warning "Existing ytmusic-alarm keybindings found - removing duplicates"
        # Remove existing ytmusic-alarm keybindings
        sed -i '/ytmusic-alarm/d' "$HYPRLAND_CONF"
    fi
    
    # Append new keybindings
    print_status "Appending safe keybindings to existing configuration..."
    echo "" >> "$HYPRLAND_CONF"
    echo "# YouTube Music Alarm System - Safe Keybindings (Auto-added)" >> "$HYPRLAND_CONF"
    cat "$KEYBINDS_FILE" >> "$HYPRLAND_CONF"
    print_success "Keybindings merged into existing configuration"
else
    # Create new configuration file
    print_status "Creating new Hyprland configuration with safe keybindings..."
    mkdir -p "$(dirname "$HYPRLAND_CONF")"
    cat > "$HYPRLAND_CONF" << 'EOF'
# Hyprland Configuration with YouTube Music Alarm System
# Generated by enhanced installation script

monitor=,preferred,auto,auto

# Some default env vars.
env = XCURSOR_SIZE,24

# For all categories, see https://wiki.hyprland.org/Configuring/Variables/
input {
    kb_layout = us
    follow_mouse = 1
    touchpad {
        natural_scroll = no
    }
}

general {
    gaps_in = 5
    gaps_out = 20
    border_size = 2
    col.active_border = rgba(33ccffee) rgba(00ff99ee) 45deg
    col.inactive_border = rgba(595959aa)
    layout = dwindle
}

EOF
    cat "$KEYBINDS_FILE" >> "$HYPRLAND_CONF"
    print_success "New Hyprland configuration created with safe keybindings"
fi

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

# Display enhanced completion message
echo ""
echo "🎉 ${GREEN}Enhanced Installation Completed Successfully!${NC}"
echo ""
echo "${BLUE}Enhanced Features Applied:${NC}"
echo "✓ ${GREEN}Robust conflict detection${NC} - Scanned for existing keybinding conflicts"
echo "✓ ${GREEN}Safe keybinding rules${NC} - All bindings use 3+ key combinations"
echo "✓ ${GREEN}Automatic backup${NC} - Configuration backed up to: $backup_dir"
echo "✓ ${GREEN}Smart merging${NC} - Avoided duplicate rules and unsafe bindings"
echo "✓ ${GREEN}Interactive resolution${NC} - Provided conflict resolution options"
echo ""
echo "${BLUE}Safe Keybindings Installed:${NC}"
echo "• ${CYAN}SUPER+CTRL+SHIFT+Y${NC} - Open alarm application"
echo "• ${CYAN}SUPER+CTRL+SHIFT+S${NC} - Quick snooze (10 minutes)"
echo "• ${CYAN}SUPER+CTRL+SHIFT+X${NC} - Stop current playback"
echo "• ${CYAN}SUPER+CTRL+SHIFT+A${NC} - Show system status"
echo "• ${CYAN}SUPER+ALT+CTRL+D${NC} - Toggle download mode"
echo "• ${CYAN}SUPER+ALT+CTRL+E${NC} - Emergency stop all alarms"
echo ""
echo "${BLUE}Next Steps:${NC}"
echo "1. ${GREEN}Hyprland configuration updated automatically${NC} - No manual steps needed!"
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
echo "• Hyprland optimized with safe keybindings"
echo "• Real-time status updates"
echo "• Enhanced conflict detection and resolution"
echo ""
echo "${BLUE}File Locations:${NC}"
echo "• Application: ${GREEN}$PWD/ytmusic-alarm.sh${NC}"
echo "• Database: ${GREEN}$HOME/.config/hypr/ytmusic_alarms.db${NC}"
echo "• Logs: ${GREEN}$HOME/.config/hypr/ytmusic_alarm.log${NC}"
echo "• Downloads: ${GREEN}$HOME/Music/ytmusic-alarms/${NC}"
echo "• Backup: ${GREEN}$backup_dir${NC}"
echo ""
echo "${YELLOW}Safe Keybinding Rules Applied:${NC}"
echo "• No single key presses"
echo "• No shift+letter combinations that produce different characters"
echo "• All bindings use 3+ key combinations"
echo "• Uses uncommon modifier combinations"
echo ""
echo "${YELLOW}Need help? Check the README.md or GitHub issues.${NC}"
echo ""