"""
otp/widgets/shared.py — Reusable UI primitives styled with Apple light tokens.
"""

from PyQt5.QtWidgets import QLineEdit, QPushButton, QLabel, QFrame, QApplication
from PyQt5.QtCore    import Qt
from PyQt5.QtGui     import QColor, QFont

from otp.theme import (
    SURF, SURF2, SURF3, BORDER, BORDER2,
    T1, T2, T3, BLUE, BLUE_BG, FUI, FMONO
)


class Field(QLineEdit):
    """Styled text input with Apple light look."""

    def __init__(self, placeholder: str = "", mono: bool = False, parent=None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        ff = FMONO if mono else FUI
        self.setStyleSheet(f"""
            QLineEdit {{
                background: {SURF2};
                border: 1px solid {BORDER};
                border-radius: 10px;
                color: {T1};
                padding: 11px 14px;
                font-size: 15px;
                font-family: {ff};
                letter-spacing: {2 if mono else 0}px;
                selection-background-color: {BLUE};
            }}
            QLineEdit:focus {{
                border: 1.5px solid {BLUE};
                background: {SURF};
            }}
        """)
        self.setMinimumHeight(46)


class PrimaryBtn(QPushButton):
    """Solid blue button — primary action."""

    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(44)
        self.setStyleSheet(f"""
            QPushButton {{
                background: {BLUE};
                color: #FFFFFF;
                border: none;
                border-radius: 10px;
                font-size: 14px;
                font-weight: 600;
                font-family: {FUI};
                padding: 0 22px;
            }}
            QPushButton:hover   {{ background: #1A8EFF; }}
            QPushButton:pressed {{ background: #005FCC; }}
            QPushButton:disabled {{
                background: {SURF2};
                color: {T3};
            }}
        """)


class SecondaryBtn(QPushButton):
    """Outlined / ghost button — secondary action."""

    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(44)
        self.setStyleSheet(f"""
            QPushButton {{
                background: {SURF};
                color: {BLUE};
                border: 1px solid {BORDER};
                border-radius: 10px;
                font-size: 14px;
                font-weight: 500;
                font-family: {FUI};
                padding: 0 22px;
            }}
            QPushButton:hover   {{ background: {BLUE_BG}; border-color: {BLUE}; }}
            QPushButton:pressed {{ background: {SURF2}; }}
        """)


class CopyLabel(QLabel):
    """
    Large monospaced result label that copies its text to clipboard on click.
    Shows a brief '✓ Copiado' feedback.
    """

    def __init__(self, parent=None):
        super().__init__("—", parent)
        self.setAlignment(Qt.AlignCenter)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip("Clic para copiar")
        self._base_style = f"""
            font-size: 38px;
            font-weight: 300;
            font-family: {FMONO};
            color: {T1};
            letter-spacing: 10px;
            background: {SURF2};
            border: 1px solid {BORDER};
            border-radius: 12px;
            padding: 16px;
        """
        self._copy_style = f"""
            font-size: 38px;
            font-weight: 300;
            font-family: {FMONO};
            color: #34C759;
            letter-spacing: 10px;
            background: #E6F9ED;
            border: 1.5px solid #34C759;
            border-radius: 12px;
            padding: 16px;
        """
        self.setStyleSheet(self._base_style)
        self.setMinimumHeight(82)
        self._reset_timer = None

    def mousePressEvent(self, _):
        text = self.text()
        if text and text != "—":
            QApplication.clipboard().setText(text)
            self.setStyleSheet(self._copy_style)
            from PyQt5.QtCore import QTimer
            t = QTimer(self)
            t.setSingleShot(True)
            t.timeout.connect(lambda: self.setStyleSheet(self._base_style))
            t.start(1200)


class SectionTitle(QLabel):
    """Small all-caps section heading."""

    def __init__(self, text: str, parent=None):
        super().__init__(text.upper(), parent)
        self.setStyleSheet(f"""
            font-size: 11px;
            font-weight: 700;
            color: {T3};
            font-family: {FUI};
            letter-spacing: 0.8px;
        """)


class Divider(QFrame):
    """1px horizontal separator."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.HLine)
        self.setFixedHeight(1)
        self.setStyleSheet(f"background: {BORDER}; border: none;")


class StatusPill(QLabel):
    """Coloured pill label for mode/status indication."""

    def __init__(self, text: str = "—", parent=None):
        super().__init__(text, parent)
        self.setAlignment(Qt.AlignCenter)
        self._set(text, T3, SURF2)

    def set_blue(self, text: str):
        self._set(text, BLUE, BLUE_BG)

    def set_green(self, text: str):
        from otp.theme import GREEN, GREEN_BG
        self._set(text, GREEN, GREEN_BG)

    def set_neutral(self, text: str = "—"):
        self._set(text, T3, SURF2)

    def _set(self, text, fg, bg):
        self.setText(text)
        self.setStyleSheet(f"""
            font-size: 11px;
            font-weight: 700;
            font-family: {FUI};
            letter-spacing: 0.6px;
            color: {fg};
            background: {bg};
            border-radius: 8px;
            padding: 4px 12px;
        """)
