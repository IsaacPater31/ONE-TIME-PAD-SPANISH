"""
otp/widgets/gear.py — Animated dual-gear widget drawn with QPainter.
Big gear (blue) + small gear (green) counter-rotate when spinning.
"""

import math
from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore    import Qt, QTimer, QRect
from PyQt5.QtGui     import QPainter, QColor, QFont, QPen, QBrush, QPainterPath

from otp.theme import (
    BG, SURF, BORDER, T1, T2, BLUE, GREEN
)


class GearWidget(QWidget):
    """Two counter-rotating gears. Shows step info when spinning."""

    SIZE = 200

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(self.SIZE, self.SIZE)
        self.setAttribute(Qt.WA_StyledBackground, False)
        self._angle   = 0.0
        self._running = False
        self._step    = ""
        self._op      = ""
        self._letter  = ""

        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)

    # ── Public API ────────────────────────────────────────────────────────────
    def start(self):
        self._running = True
        self._timer.start(16)   # ~60 fps

    def stop(self):
        self._running = False
        self._timer.stop()
        self.update()

    def set_info(self, step: str = "", op: str = "", letter: str = ""):
        self._step   = step
        self._op     = op
        self._letter = letter
        self.update()

    def reset(self):
        self._running = False
        self._timer.stop()
        self._step = self._op = self._letter = ""
        self._angle = 0.0
        self.update()

    # ── Internal ──────────────────────────────────────────────────────────────
    def _tick(self):
        self._angle = (self._angle + 2.0) % 360
        self.update()

    def _gear_path(self, cx, cy, r_out, r_in, teeth, offset_deg):
        path  = QPainterPath()
        step  = 360.0 / teeth
        half  = step * 0.38
        first = True
        for i in range(teeth):
            a0 = math.radians(offset_deg + i * step - half)
            a1 = math.radians(offset_deg + i * step + half)
            a2 = math.radians(offset_deg + i * step + step * 0.5 - half * 0.55)
            a3 = math.radians(offset_deg + i * step + step * 0.5 + half * 0.55)
            pts = [
                (cx + r_out * math.cos(a0), cy + r_out * math.sin(a0)),
                (cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)),
                (cx + r_in  * math.cos(a2), cy + r_in  * math.sin(a2)),
                (cx + r_in  * math.cos(a3), cy + r_in  * math.sin(a3)),
            ]
            if first:
                path.moveTo(*pts[0]); first = False
            for pt in pts:
                path.lineTo(*pt)
        path.closeSubpath()
        return path

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        W, H = self.width(), self.height()

        # transparent background (card handles bg)
        p.fillRect(0, 0, W, H, QColor(SURF))

        # ── Big gear ──────────────
        g1x, g1y   = W * 0.40, H * 0.44
        g1ro, g1ri = 52, 36
        g1col = QColor(BLUE) if self._running else QColor(BORDER)
        pen = QPen(QColor(SURF)); pen.setWidth(2); p.setPen(pen)
        p.setBrush(QBrush(g1col))
        p.drawPath(self._gear_path(g1x, g1y, g1ro, g1ri, 12, self._angle))
        # hub
        p.setBrush(QBrush(QColor(SURF))); p.setPen(Qt.NoPen)
        p.drawEllipse(int(g1x - 11), int(g1y - 11), 22, 22)

        # ── Small gear (counter-rotate) ──
        ratio      = g1ro / 30.0
        g2x, g2y   = g1x + g1ro + 26, g1y - 20
        g2ro, g2ri = 30, 20
        g2col = QColor(GREEN) if self._running else QColor(BORDER)
        pen2 = QPen(QColor(SURF)); pen2.setWidth(2); p.setPen(pen2)
        p.setBrush(QBrush(g2col))
        p.drawPath(self._gear_path(g2x, g2y, g2ro, g2ri, 7, -self._angle * ratio))
        p.setBrush(QBrush(QColor(SURF))); p.setPen(Qt.NoPen)
        p.drawEllipse(int(g2x - 7), int(g2y - 7), 14, 14)

        # ── Step label (top) ──────
        p.setPen(QColor(T2))
        p.setFont(QFont("Segoe UI", 8))
        p.drawText(QRect(0, int(H * 0.74), W, 18), Qt.AlignCenter, self._step)

        # ── Result letter (prominent) ──
        if self._letter:
            p.setPen(QColor(BLUE))
            p.setFont(QFont("Consolas", 20, QFont.Bold))
            p.drawText(QRect(0, int(H * 0.82), W, 30), Qt.AlignCenter, self._letter)
