from PySide6.QtCore import QTimer

class Animator:
    def __init__(self, duration=500):
        self.duration = duration if duration is not None else 85

        self.timer = QTimer()
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self._off)

        self.widget = None
        self.previous_state = "idle"

    def flash(self, widget, state="correct"):
        if self.widget:
            self.widget.set_state(self.previous_state)

        self.widget = widget
        self.previous_state = "idle" if widget.state in ["correct", "typo"] else widget.state
        self.widget.set_state(state)

        self.timer.start(self.duration)

    def _off(self):
        if self.widget:
            self.widget.set_state(self.previous_state)
            self.widget = None