"""
otp_cipher.py — Entry point.
Launches the One-Time Pad educational application.

Structure:
  otp/
    logic.py          — pure cipher logic (encrypt, decrypt, alphabet)
    theme.py          — Apple light design tokens
    widgets/
      gear.py         — animated dual-gear QPainter widget
      table.py        — animated operations table
      shared.py       — reusable UI primitives (Field, Buttons, CopyLabel…)
    views/
      left_panel.py   — input card, result, gear, log box
      right_panel.py  — operations table + alphabet legend
      main_window.py  — main controller & animation loop
"""

import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui     import QPalette, QColor
from PyQt5.QtCore    import Qt

from otp.theme          import BG, SURF, SURF2, T1, T3, BLUE
from otp.views.main_window import MainWindow


def build_palette() -> QPalette:
    """Apply Apple light palette to the whole application."""
    pal = QPalette()
    pairs = [
        (QPalette.Window,            BG),
        (QPalette.WindowText,        T1),
        (QPalette.Base,              SURF),
        (QPalette.AlternateBase,     SURF2),
        (QPalette.Text,              T1),
        (QPalette.BrightText,        "#FFFFFF"),
        (QPalette.Button,            SURF2),
        (QPalette.ButtonText,        T1),
        (QPalette.PlaceholderText,   T3),
        (QPalette.Highlight,         BLUE),
        (QPalette.HighlightedText,   "#FFFFFF"),
        (QPalette.ToolTipBase,       SURF),
        (QPalette.ToolTipText,       T1),
    ]
    for role, color in pairs:
        pal.setColor(role, QColor(color))
    return pal


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setPalette(build_palette())
    app.setApplicationName("One-Time Pad")

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
