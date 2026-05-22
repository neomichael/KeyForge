from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QTextBrowser
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from ui.keyboard_widget import KeyboardWidget
from core.animator import Animator
import os
import time
from datetime import datetime
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("KeyForge - Typing Practice")
        self.setStyleSheet("background-color: #1a1a1a;")

        self.animator = Animator(None)
        self.keyboard = KeyboardWidget(self.animator)

        central_widget = QWidget()
        self.main_layout = QVBoxLayout(central_widget)
        
        self.display = QTextBrowser()
        self.display.setFocusPolicy(Qt.NoFocus)
        self.display.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.display.setFont(QFont("Consolas", 22))
        self.display.setFixedHeight(220)
        self.display.setStyleSheet("background-color: #2b2b2b; padding: 20px; border-radius: 8px; margin-bottom: 20px; border: none;")
        
        self.main_layout.addWidget(self.display)
        self.main_layout.addWidget(self.keyboard)

        self.setCentralWidget(central_widget)

        self.pattern = ""
        self.load_pattern()
        self.reset_game()

    def reset_game(self):
        self.current_idx = 0
        self.total_clicks = 0
        self.effective_clicks = 0
        self.miss_clicks = 0
        self.start_time = None
        self.is_finished = False
        self.display.setFont(QFont("Consolas", 22))
        self.update_teleprompter()

    def get_config_dir(self):
        if getattr(sys, 'frozen', False):
            # If running as a compiled PyInstaller executable, use the .exe directory
            base_dir = os.path.dirname(sys.executable)
        else:
            # If running from source code, use the parent directory of this script
            base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        return os.path.join(base_dir, "config")

    def load_pattern(self):
        config_dir = self.get_config_dir()
        pattern_file = os.path.join(config_dir, "pattern.txt")
        
        os.makedirs(config_dir, exist_ok=True)
        if not os.path.exists(pattern_file):
            with open(pattern_file, "w", encoding="utf-8") as f:
                f.write("THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG.")
                
        with open(pattern_file, "r", encoding="utf-8") as f:
            self.pattern = f.read().replace('\n', ' ').strip()
            self.pattern = self.pattern.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
            
        if not self.pattern:
            self.pattern = "PLEASE ADD TEXT TO CONFIG/PATTERN.TXT"

    def update_teleprompter(self):
        if not self.pattern:
            return

        typed = self.pattern[:self.current_idx]
        if self.current_idx < len(self.pattern):
            current = self.pattern[self.current_idx]
            upcoming = self.pattern[self.current_idx + 1:]
        else:
            current = ""
            upcoming = ""

        html = f'<span style="color: #666666;">{typed}</span><a name="cursor"></a><span style="background-color: #ffd700; color: #000000;">{current if current.strip() else "&nbsp;"}</span><span style="color: #ffffff;">{upcoming}</span>'
        self.display.setHtml(html)
        self.display.scrollToAnchor("cursor")

    def finish_game(self):
        self.is_finished = True
        end_time = time.time()
        elapsed_minutes = max((end_time - self.start_time) / 60.0, 0.0001) if self.start_time else (1 / 60.0)
        
        effective_rate = (self.effective_clicks / self.total_clicks * 100) if self.total_clicks > 0 else 0
        miss_rate = 100 - effective_rate
        speed = self.effective_clicks / elapsed_minutes

        config_dir = self.get_config_dir()
        record_file = os.path.join(config_dir, "record.txt")
        dt_string = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open(record_file, "a", encoding="utf-8") as f:
            f.write(f"{effective_rate:.2f},{miss_rate:.2f},{speed:.2f} {dt_string}\n")

        self.display.setFont(QFont("Consolas", 14))
        
        html = f"""
        <div align="center" style="color: #ffffff; line-height: 1.2;">
            <h2 style="margin: 0 0 10px 0;">Score Board</h2>
            <p style="font-size: 11pt; margin: 5px 0;">Total Clicks: {self.total_clicks} &nbsp;|&nbsp; Effective Clicks: {self.effective_clicks} &nbsp;|&nbsp; Miss Hits: {self.miss_clicks}</p>
            <p style="font-size: 11pt; margin: 5px 0;">Effective Rate: {effective_rate:.2f}% &nbsp;|&nbsp; Miss Rate: {miss_rate:.2f}%</p>
            <p style="font-size: 11pt; margin: 5px 0;">Typing Speed: {speed:.2f} CPM</p>
            <p style="font-size: 11pt; color: #aaaaaa; margin: 5px 0;">Press any key to restart...</p>
        </div>
        """
        self.display.setHtml(html)
        self.keyboard.clear_highlights()

    def keyPressEvent(self, event):
        if self.is_finished:
            self.reset_game()
            return

        key = event.text()
        if event.key() == Qt.Key_Space:
            key = ' '

        if not key:
            return

        if self.start_time is None:
            self.start_time = time.time()

        self.total_clicks += 1

        expected = self.pattern[self.current_idx]
        mapped_key = 'SPACE' if key == ' ' else key.upper()

        shift_map = {
            '!': '1', '@': '2', '#': '3', '$': '4', '%': '5',
            '^': '6', '&': '7', '*': '8', '(': '9', ')': '0',
            '_': '-', '+': '=', '{': '[', '}': ']', '|': '\\',
            ':': ';', '"': "'", '<': ',', '>': '.', '?': '/',
            '~': '`'
        }
        mapped_key = shift_map.get(mapped_key, mapped_key)

        if key == expected:
            self.effective_clicks += 1
            if mapped_key in self.keyboard.keys:
                self.animator.flash(self.keyboard.keys[mapped_key], "correct")
            self.current_idx += 1
            
            if self.current_idx >= len(self.pattern):
                self.finish_game()
            else:
                self.update_teleprompter()
        else:
            self.miss_clicks += 1
            if mapped_key in self.keyboard.keys:
                self.animator.flash(self.keyboard.keys[mapped_key], "typo")