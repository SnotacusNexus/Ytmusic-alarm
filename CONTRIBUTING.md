# 🤝 Contributing to YouTube Music Alarm

We love your input! We want to make contributing to YouTube Music Alarm as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features
- Becoming a maintainer

## 🎯 We Develop with Github
We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## 📝 We Use [Github Flow](https://guides.github.com/introduction/flow/index.html)
Pull requests are the best way to propose changes to the codebase. We actively welcome your pull requests:

1. Fork the repo and create your branch from `main`.
2. If you've added code that should be tested, add tests.
3. If you've changed APIs, update the documentation.
4. Ensure the test suite passes.
5. Make sure your code lints.
6. Issue that pull request!

## 📋 Any contributions you make will be under the GPL v3 Software License
When you submit code changes, your submissions are understood to be under the same [GPL v3 License](LICENSE) that covers the project. Feel free to contact the maintainers if that's a concern.

## 🐛 Report bugs using Github's [issues](https://github.com/SnotacusNexus/Ytmusic-alarn/issues)
We use GitHub issues to track public bugs. Report a bug by [opening a new issue](); it's that easy!

## 🐛 Write bug reports with detail, background, and sample code

**Great Bug Reports** tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can.
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

People *love* thorough bug reports. I'm not even kidding.

## 💡 Use a Consistent Coding Style

* Use tabs for indentation
* You can try running `bash -n` for syntax check
* Comment your code when necessary
* Keep functions focused and modular

## 🎵 Feature Areas That Need Help

### High Priority
- **Mobile Companion App** - React Native or Flutter app
- **Cloud Backup** - Sync alarms across devices
- **Web Interface** - Browser-based alarm management
- **Additional Music Services** - Spotify, SoundCloud, etc.

### Medium Priority
- **Theme System** - Customizable UI themes
- **Advanced Scheduling** - Recurring patterns, holidays
- **Statistics** - Usage analytics and reports
- **Plugin System** - Extensible architecture

### Low Priority
- **Internationalization** - Multi-language support
- **Accessibility** - Screen reader support
- **Performance Optimization** - Faster startup and response

## 🔧 Development Setup

### Prerequisites
```bash
# Required for development
sudo apt install zenity sqlite3 yt-dlp mpv shellcheck

# For testing
sudo apt install bats  # Bash Automated Testing System
```

### Testing Your Changes
```bash
# Syntax check
shellcheck ytmusic-alarm.sh

# Test basic functionality
./ytmusic-alarm.sh test

# Test GUI components
./ytmusic-alarm.sh app
```

### Code Structure
```
ytmusic-alarm.sh
├── Database Functions
│   ├── init_database()
│   ├── add_alarm()
│   ├── list_alarms()
│   └── delete_alarm()
├── GUI Functions
│   ├── single_application_gui()
│   ├── alarm_popup_gui()
│   └── global_settings_gui()
├── Music Functions
│   ├── play_music()
│   ├── search_music()
│   └── download_music()
└── System Functions
    ├── check_alarms()
    ├── start_daemon()
    └── stop_daemon()
```

## 📚 License
By contributing, you agree that your contributions will be licensed under its GPL v3 License.

## 🙏 References
This document was adapted from the open-source contribution guidelines for [Facebook's Draft](https://github.com/facebook/draft-js/blob/a9316a723f9e918afde44dea68b5f9f39b7d9b00/CONTRIBUTING.md).