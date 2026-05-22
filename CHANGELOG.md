# Changelog

## [Unreleased]
- **Added**: `CHANGELOG.md` to track version control and changes.
- **Added**: Teleprompter display widget in `MainWindow` with wrapping and consistent space tracking.
- **Added**: Auto-creation of `config/pattern.txt` to store the target typing strings.
- **Added**: Missing `SPACE` bar mapped to `keyboard_layout.py`.
- **Modified**: `KeyWidget` logic to handle `idle`, `correct` (green), `typo` (red), and `next` (yellow) color states.
- **Modified**: `MainWindow` input loop refactored for live character validation against the pattern stream.
- **Modified**: `Animator` adjusted to safely flash temporarily overriding key states and reverting correctly.
- **Fixed**: Monitor display text alignment to left-top, resolving leading space issues from HTML formatting.
- **Fixed**: Removed "next" character yellow highlight from the keyboard, keeping color drawing strictly on the monitor.
- **Modified**: Ignored modifier keys (Shift, Caps Lock, etc.) in key press events to avoid false typos.
- **Modified**: Made pattern matching case-sensitive so Caps Lock and Shift can be accurately practiced.
- **Modified**: Adjusted `SPACE` key layout offset from `140` to `15` to physically shift it under the `C` key.
- **Added**: Scoreboard monitor display upon pattern completion with centered layout.
- **Added**: Typing performance tracking: total clicks, effective clicks, miss clicks, effective rate, miss rate, and speed.
- **Added**: Automatic result logging to `config/record.txt` in the exact `X,y,z datetime` format.
- **Modified**: Dynamically change the monitor display font size to 14 when showing results, and restore to 22 when typing.
- **Fixed**: Monitor resizing issues by enforcing a `setFixedHeight` to prevent the keyboard layout from squishing.
- **Fixed**: Converted floating-point key widths to integers to prevent PySide6 rendering glitches on layout.
- **Modified**: Sized down scoreboard detail text while maintaining title size for better visual hierarchy.
- **Fixed**: Removed the extra spacing line below the CPM result on the scoreboard.
- **Fixed**: Shift combo symbol keys (`"`, `<`, `>`, `?`, etc.) now correctly highlight their base keys.
- **Modified**: `load_pattern` automatically converts typographic smart quotes into typable straight quotes.
- **Fixed**: Path resolution in PyInstaller frozen builds so `config/pattern.txt` and `config/record.txt` are created next to the `.exe` instead of in a temporary folder.
- **Added**: Comprehensive `README.md` detailing project structure and every function.
- **Fixed**: Converted monitor display from `QLabel` to `QTextBrowser` with `scrollToAnchor` to enable automatic teleprompter scrolling for long multi-line texts.