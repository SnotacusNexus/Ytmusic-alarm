# Changelog

All notable changes to the YouTube Music Alarm System will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-11-07

### Added
- **Complete Desktop Application** - Full GUI application experience
- **Selectable Alarm List** - Click to select alarms with visual feedback
- **Context Menu Actions** - Right-click style actions for selected alarms
- **Always-on-top Alarm Popup** - Can't-miss alarm notifications with snooze/dismiss
- **Global Settings Menu** - Comprehensive system configuration
- **Real-time Status Display** - Live playback and snooze status
- **Enhanced Database** - SQLite with advanced alarm management
- **Hyprland Integration** - Native keybinds and desktop integration
- **GPL v3 License** - Open source license for community use
- **Complete Documentation** - README, user guide, troubleshooting

### Changed
- **Application Architecture** - From script-based to proper desktop application
- **User Interface** - Professional desktop application feel
- **Alarm Management** - Click-to-select with context-aware buttons
- **Navigation** - Single application window with modal dialogs

### Fixed
- **Application Mode** - Fixed `./ytmusic-alarm.sh app` command
- **Database Integrity** - Improved error handling and validation
- **Music Playback** - Better YouTube Music integration
- **Snooze System** - Reliable snooze functionality

### Technical
- **Code Structure** - Modular, maintainable bash script
- **Error Handling** - Comprehensive error checking and user feedback
- **Logging System** - Detailed system logging for troubleshooting
- **Installation Script** - Automated setup for Hyprland environments

## [0.9.0] - 2024-11-01

### Added
- Initial YouTube Music integration
- Basic alarm scheduling
- Simple GUI interface
- SQLite database backend

### Changed
- Basic script-based approach

### Fixed
- Initial bug fixes and stability improvements

---

## Versioning Scheme

- **Major version** (1.x.x): Incompatible API changes
- **Minor version** (x.1.x): New features in a backward-compatible manner
- **Patch version** (x.x.1): Backward-compatible bug fixes

## Release Process

1. Update version in main script
2. Update CHANGELOG.md
3. Create git tag
4. Push to GitHub
5. Create GitHub release

## Future Roadmap

### v1.1.0 (Planned)
- Mobile companion app
- Cloud backup integration
- Advanced scheduling features
- Theme customization

### v1.2.0 (Planned)
- Additional music services
- Plugin system
- Web interface
- Statistics and analytics