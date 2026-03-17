"""
otp/widgets/table.py — Animated operations table.
Each row expands from height 0 → 46 when inserted.
"""

from PyQt5.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
from PyQt5.QtCore    import Qt, QTimer
from PyQt5.QtGui     import QColor

from otp.theme import (
    SURF, SURF2, BORDER, T1, T2, T3, FUI, FMONO,
    BLUE, BLUE_BG, AMBER, scrollbar_css
)

MOD = 27


class OpsTable(QTableWidget):
    """
    7-column table.  Columns: M | Nº | K | Nº | Operación | Res | Letra
    Rows animate in one by one.
    """

    HEADERS = ["  M  ", " Nº ", "  K  ", " Nº ", "   Operación (mod 27)   ", "Res ", " → "]

    def __init__(self, parent=None):
        super().__init__(0, 7, parent)
        self.setHorizontalHeaderLabels(self.HEADERS)

        hh = self.horizontalHeader()
        hh.setSectionResizeMode(QHeaderView.Stretch)
        hh.setSectionResizeMode(4, QHeaderView.ResizeToContents)

        self.verticalHeader().setVisible(False)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.setSelectionMode(QTableWidget.NoSelection)
        self.setFocusPolicy(Qt.NoFocus)
        self.setShowGrid(False)
        self.setVerticalScrollMode(QTableWidget.ScrollPerPixel)

        self.setStyleSheet(f"""
            QTableWidget {{
                background: {SURF};
                border: 1px solid {BORDER};
                border-radius: 14px;
                color: {T1};
                font-size: 13px;
                font-family: {FMONO};
                outline: 0;
            }}
            QHeaderView::section {{
                background: {SURF2};
                color: {T3};
                font-size: 10px;
                font-weight: 700;
                font-family: {FUI};
                letter-spacing: 0.5px;
                text-transform: uppercase;
                padding: 9px 0;
                border: none;
                border-bottom: 1px solid {BORDER};
            }}
            QTableWidget::item {{
                padding: 11px 6px;
                border-bottom: 1px solid {SURF2};
                color: {T2};
            }}
            {scrollbar_css()}
        """)

    # ── Public ────────────────────────────────────────────────────────────────
    def drop_row(self, step: dict, active: bool = False):
        """Insert row with expand animation."""
        r = self.rowCount()
        self.insertRow(r)
        self.setRowHeight(r, 0)

        m_n, k_n, raw, res = step["m_n"], step["k_n"], step["raw"], step["result"]
        op_str = f"{m_n} {step['op']} {k_n} = {raw}  mod{MOD} = {res}"

        vals   = [step["m_ch"], str(m_n), step["k_ch"], str(k_n), op_str, str(res), step["c_ch"]]
        colors = [T1, T2, T1, T2, T2, AMBER, BLUE]

        for col, (val, color) in enumerate(zip(vals, colors)):
            item = QTableWidgetItem(val)
            item.setTextAlignment(Qt.AlignCenter)
            item.setForeground(QColor(color))
            if active:
                item.setBackground(QColor(BLUE_BG))
            self.setItem(r, col, item)

        self._animate_row(r)
        self.scrollToBottom()

    def reset(self):
        self.setRowCount(0)

    # ── Internal ──────────────────────────────────────────────────────────────
    def _animate_row(self, row: int):
        frames = [0, 10, 22, 34, 43, 46]
        i = [0]

        def step():
            if i[0] >= len(frames):
                t.stop()
                return
            self.setRowHeight(row, frames[i[0]])
            i[0] += 1

        t = QTimer(self)
        t.timeout.connect(step)
        t.start(14)
