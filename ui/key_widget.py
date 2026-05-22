from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor
from PySide6.QtCore import Qt

class KeyWidget(QWidget):
    def __init__(self, key):
        super().__init__()
        self.key = key
        self.state = "idle"

        self.setFixedHeight(60)

        # variable width rules
        if key in ["SPACE"]:
            self.setFixedWidth(300)
        elif key in ["SHIFT", "ENTER", "BACKSPACE", "TAB", "CAPS", "CTRL", "ALT"]:
            self.setFixedWidth(120)
        elif len(key) == 1:
            self.setFixedWidth(60)
        else:
            self.setFixedWidth(90)

    def set_active(self, state: bool):
        self.set_state("correct" if state else "idle")

    def set_state(self, state: str):
        self.state = state
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)

        if self.state == "correct":
            color = QColor(144, 238, 144)
        elif self.state == "typo":
            color = QColor(255, 99, 71)
        elif self.state == "next":
            color = QColor(255, 215, 0)
        else:
            color = QColor(50, 50, 50)

        painter.fillRect(self.rect(), color)

        text_color = Qt.black if self.state in ["correct", "next"] else Qt.white
        painter.setPen(text_color)
        painter.drawText(self.rect(), Qt.AlignCenter, self.key)