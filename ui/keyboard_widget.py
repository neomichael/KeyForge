from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
)

from ui.key_widget import KeyWidget
from config.keyboard_layout import KEY_LAYOUT

class KeyboardWidget(QWidget):
    KEY_SIZE = 55
    KEY_SPACING = 5

    def __init__(self, animator):
        super().__init__()

        self.animator = animator
        self.keys = {}

        main_layout = QVBoxLayout()
        main_layout.setSpacing(self.KEY_SPACING)
        main_layout.setContentsMargins(20, 20, 20, 20)

        self.setLayout(main_layout)

        # build rows
        for row in KEY_LAYOUT:

            row_layout = QHBoxLayout()
            row_layout.setSpacing(self.KEY_SPACING)

            # center entire row
            row_layout.addStretch()

            # row offset support
            offset = 0
            if isinstance(row[0], dict) and "offset" in row[0]:
                offset = row[0]["offset"]
                row = row[1:]

            if offset:
                row_layout.addSpacing(offset)

            # add keys
            for item in row:

                key = item["key"]
                width = item.get("width", 1)

                key_widget = KeyWidget(key)

                key_widget.setFixedSize(
                    int(self.KEY_SIZE * width),
                    self.KEY_SIZE
                )

                row_layout.addWidget(key_widget)

                self.keys[key] = key_widget

            # center entire row
            row_layout.addStretch()

            main_layout.addLayout(row_layout)

        # vertically center keyboard
        main_layout.addStretch()

    def clear_highlights(self):
        for widget in self.keys.values():
            if widget.state == "next":
                widget.set_state("idle")