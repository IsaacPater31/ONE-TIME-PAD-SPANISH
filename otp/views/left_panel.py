"""
otp/views/left_panel.py — Left column: inputs, result, gear + log box.
"""

from PyQt5.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QFrame, QLabel, QTextEdit, QSizePolicy
)
from PyQt5.QtCore import Qt

from otp.theme   import BG, SURF, SURF2, BORDER, T1, T2, T3, FUI, FMONO, BLUE, GREEN, scrollbar_css
from otp.widgets.shared import (
    Field, PrimaryBtn, SecondaryBtn, CopyLabel, SectionTitle, Divider, StatusPill
)
from otp.widgets.gear import GearWidget


class LeftPanel(QVBoxLayout):
    """
    Assembles the left column and exposes:
      - msg_field, key_field (QLineEdit)
      - btn_encrypt, btn_decrypt, btn_example (QPushButton)
      - result_lbl (CopyLabel)
      - gear (GearWidget)
      - log_box (QTextEdit, read-only)
      - len_lbl, mode_pill (status labels)
    """

    def __init__(self, parent=None):
        super().__init__()
        self.setSpacing(14)
        self._build()

    # ── Build ─────────────────────────────────────────────────────────────────
    def _build(self):
        self.addWidget(self._input_card())
        self.addWidget(self._result_card())
        self.addWidget(self._gear_card())
        self.addWidget(self._log_card())

    # ── Input card ────────────────────────────────────────────────────────────
    def _input_card(self):
        card = _card()
        lay  = QVBoxLayout(card)
        lay.setContentsMargins(22, 20, 22, 20)
        lay.setSpacing(12)

        lay.addWidget(SectionTitle("Entrada"))
        lay.addWidget(Divider())

        # Mensaje row with length indicator
        m_row = QHBoxLayout()
        m_lbl = _subtle("Mensaje")
        m_row.addWidget(m_lbl)
        m_row.addStretch()
        self.len_lbl = QLabel("0 / 0")
        self.len_lbl.setStyleSheet(f"font-size:11px; color:{T3}; font-family:{FUI};")
        m_row.addWidget(self.len_lbl)
        lay.addLayout(m_row)
        self.msg_field = Field("Ej: HOLA", mono=True)
        lay.addWidget(self.msg_field)

        lay.addWidget(_subtle("Clave"))
        self.key_field = Field("Ej: TREN", mono=True)
        lay.addWidget(self.key_field)

        lay.addWidget(Divider())

        # Buttons
        row1 = QHBoxLayout(); row1.setSpacing(8)
        self.btn_encrypt = PrimaryBtn("🔒  Cifrar")
        self.btn_decrypt = SecondaryBtn("🔓  Descifrar")
        row1.addWidget(self.btn_encrypt)
        row1.addWidget(self.btn_decrypt)
        lay.addLayout(row1)

        self.btn_random_key = SecondaryBtn("🎲  Generar Clave Aleatoria")
        lay.addWidget(self.btn_random_key)

        return card

    # ── Result card ───────────────────────────────────────────────────────────
    def _result_card(self):
        card = _card()
        lay  = QVBoxLayout(card)
        lay.setContentsMargins(22, 16, 22, 16)
        lay.setSpacing(8)

        hdr = QHBoxLayout()
        hdr.addWidget(SectionTitle("Resultado"))
        hdr.addStretch()
        self.mode_pill = StatusPill()
        hdr.addWidget(self.mode_pill)
        lay.addLayout(hdr)

        self.result_lbl = CopyLabel()
        lay.addWidget(self.result_lbl)

        return card

    # ── Gear card ─────────────────────────────────────────────────────────────
    def _gear_card(self):
        card = _card()
        lay  = QVBoxLayout(card)
        lay.setContentsMargins(0, 14, 0, 14)
        lay.setAlignment(Qt.AlignCenter)
        self.gear = GearWidget()
        lay.addWidget(self.gear, 0, Qt.AlignCenter)
        return card

    # ── Log card ──────────────────────────────────────────────────────────────
    def _log_card(self):
        """Step-by-step text log shown below the gear."""
        card = _card()
        lay  = QVBoxLayout(card)
        lay.setContentsMargins(18, 14, 18, 14)
        lay.setSpacing(6)

        lay.addWidget(SectionTitle("Operación en curso"))
        lay.addWidget(Divider())

        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        self.log_box.setFixedHeight(80)
        self.log_box.setStyleSheet(f"""
            QTextEdit {{
                background: {SURF2};
                border: 1px solid {BORDER};
                border-radius: 8px;
                color: {T1};
                font-size: 12.5px;
                font-family: {FMONO};
                padding: 6px 10px;
            }}
            {scrollbar_css()}
        """)
        lay.addWidget(self.log_box)
        return card


# ── Helpers ───────────────────────────────────────────────────────────────────
def _card() -> QFrame:
    f = QFrame()
    f.setStyleSheet(f"background:{SURF}; border:1px solid {BORDER}; border-radius:16px;")
    return f


def _subtle(text: str) -> QLabel:
    lbl = QLabel(text)
    lbl.setStyleSheet(f"font-size:12px; font-weight:600; color:{T3}; font-family:{FUI}; letter-spacing:0.4px;")
    return lbl
