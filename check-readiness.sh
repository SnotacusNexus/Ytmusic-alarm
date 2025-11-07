#!/bin/bash
# YouTube Music Alarm - Repository Readiness Check

echo "🎵 YouTube Music Alarm - Repository Readiness Check"
echo "=================================================="
echo ""

# Check script permissions
echo "1. Checking script permissions..."
scripts=("ytmusic-alarm.sh" "install-hyprland.sh" "uninstall.sh")
all_executable=true

for script in "${scripts[@]}"; do
    if [[ -x "$script" ]]; then
        echo "   ✓ $script: executable"
    else
        echo "   ✗ $script: NOT executable"
        all_executable=false
    fi
done

# Check required files
echo ""
echo "2. Checking required files..."
required_files=(
    "README.md"
    "LICENSE" 
    "CHANGELOG.md"
    "CONTRIBUTING.md"
    ".gitignore"
    "ytmusic-alarm.sh"
    "install-hyprland.sh"
    "uninstall.sh"
    "docs/user-guide.md"
    "docs/troubleshooting.md"
    "examples/basic-setup.md"
    "examples/advanced-features.md"
    "screenshots/README.md"
)

all_files_present=true
for file in "${required_files[@]}"; do
    if [[ -f "$file" ]]; then
        echo "   ✓ $file: present"
    else
        echo "   ✗ $file: MISSING"
        all_files_present=false
    fi
done

# Check directory structure
echo ""
echo "3. Checking directory structure..."
directories=("docs" "examples" "screenshots")
all_directories_present=true

for dir in "${directories[@]}"; do
    if [[ -d "$dir" ]]; then
        echo "   ✓ $dir/: present"
    else
        echo "   ✗ $dir/: MISSING"
        all_directories_present=false
    fi
done

# Summary
echo ""
echo "=== READINESS SUMMARY ==="

if [[ "$all_executable" == "true" && "$all_files_present" == "true" && "$all_directories_present" == "true" ]]; then
    echo "🎉 SUCCESS: Repository is READY for GitHub!"
    echo ""
    echo "Next steps:"
    echo "1. git add ."
    echo "2. git commit -m 'Initial release: YouTube Music Alarm v1.0.0'"
    echo "3. git push -u origin main"
    echo ""
    echo "Repository contains:"
    echo "• Main application: ytmusic-alarm.sh"
    echo "• Installation: install-hyprland.sh"
    echo "• Uninstallation: uninstall.sh"
    echo "• Documentation: README.md, user guide, troubleshooting"
    echo "• Examples: basic setup, advanced features"
    echo "• License: GPL v3"
    echo "• Screenshots: placeholder structure"
else
    echo "⚠️  WARNING: Repository is NOT ready for GitHub"
    echo ""
    echo "Issues found:"
    [[ "$all_executable" == "false" ]] && echo "• Some scripts are not executable"
    [[ "$all_files_present" == "false" ]] && echo "• Some required files are missing"
    [[ "$all_directories_present" == "false" ]] && echo "• Some directories are missing"
fi

echo ""
echo "Total files in repository:"
find . -type f | wc -l