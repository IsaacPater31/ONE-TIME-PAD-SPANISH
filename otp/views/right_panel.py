"""
otp/views/right_panel.py — Right column: table + flat alphabet strip.
"""

from PyQt5.QtWidgets import QVBoxLayout, QHBoxLayout, QFrame, QLabel
from PyQt5.QtCore    import Qt

from otp.theme          import SURF, SURF2, BORDER, T1, T3, BLUE, FUI, scrollbar_css
from otp.logic          import ALPHABET, MOD
from otp.widgets.table  import OpsTable
from otp.widgets.shared import Divider


class RightPanel(QVBoxLayout):
    """
    Assembles the right column and exposes:
      - table (OpsTable)
      - prog_lbl (step counter label)
    """

    def __init__(self, parent=None):
        super().__init__()
        self.setSpacing(10)
        self._build()

    def _build(self):
        # Table header row
        hdr = QHBoxLayout()
        tbl_title = QLabel("Tabla de Operaciones")
        tbl_title.setStyleSheet(
            f"font-size:15px; font-weight:600; color:{T1}; font-family:{FUI};"
        )
        hdr.addWidget(tbl_title)
        hdr.addStretch()
        self.prog_lbl = QLabel("")
        self.prog_lbl.setStyleSheet(f"font-size:12px; color:{T3}; font-family:{FUI};")
        hdr.addWidget(self.prog_lbl)
        self.addLayout(hdr)

        # Table (takes all remaining vertical space)
        self.table = OpsTable()
        self.addWidget(self.table, 1)

        # Flat alphabet strip — no card border, just a separator + inline text
        self.addWidget(self._alpha_strip())

    def _alpha_strip(self) -> QFrame:
        """Flat, borderless reference strip that merges seamlessly with the layout."""
        strip = QFrame()
        # No border, no background box — just transparent
        strip.setStyleSheet("background: transparent; border: none;")

        lay = QVBoxLayout(strip)
        lay.setContentsMargins(4, 6, 4, 0)
        lay.setSpacing(4)

        # Top separator line
        lay.addWidget(Divider())

        # Single-line label: "Referencia · A₀ B₁ C₂ … Ñ₁₄ …"
        label_row = QHBoxLayout()
        label_row.setSpacing(8)

        title_lbl = QLabel(f"Alfabeto · mod {MOD}")
        title_lbl.setStyleSheet(
            f"font-size:10px; font-weight:700; color:{T3}; font-family:{FUI}; letter-spacing:0.5px;"
        )
        label_row.addWidget(title_lbl)

        parts = []
        for i, ch in enumerate(ALPHABET):
            color = BLUE if ch == "Ñ" else T3
            parts.append(
                f'<span style="color:{color}; font-family:Consolas; font-size:10px;">'
                f'{ch}<sub style="font-size:7px;">{i}</sub></span>'
            )
        alpha_lbl = QLabel("  ".join(parts))
        alpha_lbl.setWordWrap(False)
        alpha_lbl.setStyleSheet("font-size:10px;")
        label_row.addWidget(alpha_lbl, 1)

        lay.addLayout(label_row)
        return strip

