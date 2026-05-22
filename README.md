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

## 2. Detailed Modules and Functions

### `main.py`
- **`main()`**: The primary entry point. It initializes the PySide6 `QApplication`, instantiates the `MainWindow`, displays it to the screen, and starts the blocking application event loop (`app.exec()`).

### `app.main_window.MainWindow(QMainWindow)`
The core application controller that orchestrates UI components, layout management, and the core game/typing logic.
- **`__init__()`**: Sets the window title and dark theme background (`#1a1a1a`). Instantiates the `Animator` (for asynchronous color flashing) and `KeyboardWidget`. Initializes the main `QTextBrowser` teleprompter display, applies CSS styling, and triggers `load_pattern()` and `reset_game()`.
- **`reset_game()`**: Prepares state for a fresh typing session. Resets tracking metrics (`current_idx`, `total_clicks`, `effective_clicks`, `miss_clicks`), clears the start timer, resets the display font size to 22, and invokes `update_teleprompter()` to render the first character.
- **`get_config_dir()`**: A path-resolution utility. It detects if the app is running as a frozen PyInstaller `.exe` (resolving to the executable's directory) or from raw source code (resolving to the project root). This guarantees `config/` files are always written to the correct adjacent folder.
- **`load_pattern()`**: Responsible for file I/O operations. Reads the target practice string from `config/pattern.txt`. If the file is missing, it auto-generates a default pangram. It parses out newline characters to create a continuous string and safely normalizes angled "smart quotes" into standard straight quotes.
- **`update_teleprompter()`**: The rendering engine for the text display. It slices `self.pattern` into three parts: `typed` (past), `current` (active target), and `upcoming` (future). It wraps these in inline CSS HTML tags to render Gray, Yellow-highlighted, and White text respectively. It also injects a `<a name="cursor"></a>` anchor and automatically scrolls to it to prevent long texts from hiding below the viewable area.
- **`finish_game()`**: Invoked immediately when `current_idx` exceeds the pattern length. It stops the clock, computes Effective Rate (accuracy %), Miss Rate, and raw Typing Speed (CPM). It appends these metrics to `config/record.txt` with a timestamp and replaces the teleprompter text with an HTML-formatted interactive Scoreboard.
- **`keyPressEvent(event)`**: The core event listener that intercepts all physical hardware keystrokes. It captures the typed character, treats `Qt.Key_Space` uniformly, and initializes the start timer on the very first stroke. It uses a `shift_map` dictionary to convert combo-symbols (like `!` or `{`) back into their physical layout equivalents (like `1` or `[`) so the virtual keyboard correctly flashes the physical key. It performs the validation check between `key` and `expected` character to determine whether to trigger a `correct` or `typo` animation and update indexes.

### `ui.keyboard_widget.KeyboardWidget(QWidget)`
Builds and manages the entire visual virtual keyboard.
- **`__init__(animator)`**: Iterates over the nested list structure in `keyboard_layout.py`. Creates a `QVBoxLayout` for rows, and `QHBoxLayout` for each row's individual keys. It dynamically applies pixel offsets to simulate mechanical staggering and injects `.addStretch()` to center the keyboard regardless of window size.
- **`clear_highlights()`**: A cleanup function called upon game completion. It iterates through the dictionary of registered `KeyWidget` components and resets any lingering specific states (like yellow guides, if used) back to `"idle"`.

### `ui.key_widget.KeyWidget(QWidget)`
Represents a single key on the visual keyboard.
- **`__init__(key)`**: Initializes a basic `QWidget` for an individual key, taking a string label (e.g., "A", "SPACE"). It sets initial fallback heights and widths, though these are ultimately overridden by the parent `KeyboardWidget` mathematical layout constraints.
- **`set_active(state: bool)`**: A legacy wrapper method for simpler boolean state toggling, mapping `True` to `"correct"` and `False` to `"idle"`.
- **`set_state(state: str)`**: The main state-updater. It accepts `"idle"`, `"correct"`, `"typo"`, or `"next"`, assigns it to the internal state, and immediately calls `self.update()` to flag the widget for a re-paint cycle.
- **`paintEvent(event)`**: Overrides the low-level PySide6 rendering system. It utilizes `QPainter` to manually draw a solid rectangle matching the size of the key widget. The background color varies strictly by state: `#90EE90` (Light Green) for correct, `#FF6347` (Tomato Red) for typo, `#FFD700` (Gold) for next, and `#323232` (Dark Gray) for idle. It dynamically inverses text color to ensure maximum readability.

### `core.animator.Animator`
Handles brief, non-blocking flash animations without freezing the main application thread.
- **`__init__(duration)`**: Initializes a PySide6 `QTimer`. It operates in "single-shot" mode so it only ticks once. The default flash duration is heavily optimized at 85 milliseconds.
- **`flash(widget, state)`**: Takes a `KeyWidget` and a desired color state (e.g., `"correct"`). It safely stores the widget's pre-flash state, forces the widget into the new highlighted state, and starts the timer.
- **`_off()`**: The asynchronous slot method that executes when the `QTimer` expires. It restores the targeted widget back to its previously recorded state, ensuring the UI cleans up after itself seamlessly.

### `config.keyboard_layout`
- **`KEY_LAYOUT`**: A declarative layout engine structure. It consists of a nested list where each sub-list is a physical keyboard row. Rows contain dictionary objects declaring `key` labels, `width` multipliers, and row `offset` values.

---

## 3. Design Principles: Margins, Spacing, and Sizing

KeyForge uses strict mathematical formulas and GUI layout principles to render an accurate, aesthetically pleasing virtual keyboard and practice monitor.

### Margins & Spacing Ideas
- **Outer Boundaries**: `main_layout.setContentsMargins(20, 20, 20, 20)` guarantees that the window borders never hug the functional components. This padding reduces visual claustrophobia.
- **Keyboard Gap (The 5px Rule)**: `self.KEY_SPACING = 5` is strictly enforced horizontally between individual `KeyWidget` buttons, and vertically between rows. 5 pixels is exactly enough to provide strong visual distinction between targets without forcing the user's eye to travel too far when mapping the virtual interface.
- **Row Staggering (Offsets)**: Mechanical keyboards aren't perfectly grid-aligned; they stagger. KeyForge utilizes custom `offset` integers in `KEY_LAYOUT` (e.g., `25` for row 2, `40` for row 3, `65` for row 4, and `15` for the Spacebar). This principle ensures that the virtual representation matches the physical angled muscle memory of a real-world typist.
- **Auto-Centering (Flexibility)**: Instead of hardcoding X/Y screen coordinates, the program relies on `.addStretch()` blocks at the start and end of `QHBoxLayouts`, and at the bottom of the `QVBoxLayout`. This responsive principle acts as invisible "springs" that perfectly center the keyboard dynamically, no matter how the user resizes the window.

### Sizing Math & Formulas
- **The Base Key Unit**: `self.KEY_SIZE = 55`. Everything is anchored to this fundamental variable (a 55x55 pixel square). Standard character keys (A-Z) have a standard `width` of 1.
- **The Multiplier Formula**: The final rendered width of any key is calculated as: `int(self.KEY_SIZE * width)`.
    - For example, if a custom key had a width of `1.5`, it would render at `82` pixels wide (55 * 1.5).
    - The SPACE bar employs a `"width": 5.5` multiplier, resulting in exactly a `302` pixel width (`55 * 5.5 = 302.5`, cast to `int`), ensuring it anchors accurately under the C, V, B, N, and M keys.
- **Fixed Height Rigidity**: While widths utilize scalable multipliers, the overall keyboard height is fiercely protected using `key_widget.setFixedSize(..., self.KEY_SIZE)`. This prevents the Qt rendering engine from arbitrarily warping the keys into rectangles during window scaling.
- **Teleprompter Sizing Protection**: The monitor display is locked with `self.display.setFixedHeight(220)`. 
    - *Why?* If the text block was allowed to dynamically resize based on content, a multi-line pattern would cause the keyboard layout below it to bounce up and down violently as lines wrapped or disappeared. Fixing it to 220 pixels guarantees the keyboard position remains absolutely static, minimizing user eye fatigue.
- **Font Selection**: Monospaced `Consolas` at `22pt` is explicitly chosen for the typing prompt. Proportional fonts (like Arial) have varying character widths (an "i" is thinner than a "W"). A monospace principle ensures that the "visual distance" between typed blocks remains totally uniform and predictable for the typist.

---

## 4. How to Use & Customize

1. **Customize Your Pattern**: Next to your `main.exe` (or in the project root if running from source), there is a `config/` directory containing `pattern.txt`. Open this in Notepad, paste whatever text you want to practice, save it, and run the program.
2. **Start Typing**: Look at the monitor and follow the yellow cursor. Green highlights mean correct strokes, red means incorrect strokes. 
3. **Review Scores**: At the end of the text, a scoreboard will display your accuracy and Speed in Characters Per Minute (CPM).
4. **Track History**: Open `config/record.txt` to view a comma-separated history of your past runs including timestamps.