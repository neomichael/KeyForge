# KeyForge

KeyForge is a local, interactive typing practice application. It features live visual keyboard feedback, WPM/CPM speed tracking, and accuracy logging.

---

## 1. Project Structure

```text
KeyForge/
│
├── main.py                     # Entry point for the application
├── app/
│   └── main_window.py          # Core application logic, layout, and game loop
├── core/
│   ├── animator.py             # Timer-based animation for keyboard flashes
│   └── input_manager.py        # Input target checking utility (if applicable)
├── config/
│   ├── keyboard_layout.py      # QWERTY physical layout mapping and sizing
│   ├── pattern.txt             # The target text the user practices typing
│   └── record.txt              # Auto-generated typing score history
└── ui/
    ├── key_widget.py           # Individual key rendering and color states
    └── keyboard_widget.py      # Keyboard layout construction and spacing
```

---

## 2. Modules and Functions

### `main.py`
- **`main()`**: Initializes the `QApplication`, creates the `MainWindow` instance, displays it, and starts the core event loop (`sys.exit(app.exec())`).

### `app.main_window.MainWindow(QMainWindow)`
The core application controller that orchestrates the UI components and the typing logic.
- **`__init__()`**: Sets up the window title, default background color, constructs the `KeyboardWidget` and `Animator`, sets up the teleprompter display (`QLabel`), and triggers the initial game load.
- **`reset_game()`**: Re-initializes tracking variables (clicks, timer, indexes) for a new typing session and resets the monitor alignment.
- **`get_config_dir()`**: A utility function that determines the proper root directory for config files. If running as a PyInstaller `.exe`, it uses the executable's folder. If running from source, it uses the project root.
- **`load_pattern()`**: Reads `config/pattern.txt`. Automatically generates the file if it doesn't exist. It strips newlines and replaces typographic smart quotes with typable straight quotes.
- **`update_teleprompter()`**: Refreshes the top monitor display using HTML to highlight the typed text (gray), the current target character (yellow highlight), and the upcoming text (white).
- **`finish_game()`**: Called when the final character is typed. Halts the timer, calculates Effective Rate, Miss Rate, and Speed (CPM). Saves the statistics to `config/record.txt` and updates the monitor to show the final Score Board.
- **`keyPressEvent(event)`**: Overrides the PySide6 event loop. Listens for user keystrokes. Maps shift-combination symbols back to physical base keys. Verifies if the typed key matches the expected character, triggers the correct/typo animation, increments scores, and advances the teleprompter index.

### `ui.keyboard_widget.KeyboardWidget(QWidget)`
Builds and manages the entire visual virtual keyboard.
- **`__init__(animator)`**: Iterates over the `KEY_LAYOUT` array to construct horizontal and vertical layouts of `KeyWidget` components, properly scaling spacing and widths.
- **`clear_highlights()`**: Loops through all instantiated keys and resets any leftover "next" (yellow) highlights back to their default idle state.

### `ui.key_widget.KeyWidget(QWidget)`
Represents a single key on the visual keyboard.
- **`__init__(key)`**: Accepts a string character. Sets fixed dimensions based on specific key categories (e.g., Spacebar is wider, modifiers are medium, letters are standard).
- **`set_active(state: bool)`**: Legacy wrapper that translates a boolean to a "correct" or "idle" visual state.
- **`set_state(state: str)`**: Accepts `"idle"`, `"correct"`, `"typo"`, or `"next"` strings, updates the internal state, and flags the widget for a redraw.
- **`paintEvent(event)`**: The PySide6 render loop. Uses a `QPainter` to draw the key's background color (green, red, yellow, or gray) and text color dynamically based on its active state.

### `core.animator.Animator`
Handles brief flash animations (colors changing and reverting) without pausing the main thread.
- **`__init__(duration)`**: Initializes a PySide6 `QTimer` set for single-shot operation. Defaults to 85 milliseconds.
- **`flash(widget, state)`**: Temporarily forces a `KeyWidget` into a target state (like `"correct"` or `"typo"`). Stores the widget's previous state, applies the new state, and starts the timer.
- **`_off()`**: The callback fired when the timer runs out. Reverts the stored widget back to its previous state.

### `config.keyboard_layout`
- **`KEY_LAYOUT`**: A nested list dictionary structure detailing rows, offsets, key string labels, and width multipliers defining the QWERTY keyboard visually.

---

## 3. How to Use & Customize

1. **Customize Your Pattern**: Next to your `main.exe` (or in the project root if running from source), there is a `config/` directory containing `pattern.txt`. Open this in Notepad, paste whatever text you want to practice, save it, and run the program.
2. **Start Typing**: Look at the monitor and follow the yellow cursor. Green highlights mean correct strokes, red means incorrect strokes. 
3. **Review Scores**: At the end of the text, a scoreboard will display your accuracy and Speed in Characters Per Minute (CPM).
4. **Track History**: Open `config/record.txt` to view a comma-separated history of your past runs including timestamps.