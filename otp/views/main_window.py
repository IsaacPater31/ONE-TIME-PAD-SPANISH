"""
otp/views/main_window.py — Controller: wires panels, logic, and animation loop.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QFrame, QLabel
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui  import QColor
import random

from otp.theme          import BG, SURF, SURF2, BORDER, T1, T2, T3, FUI, BLUE, GREEN, scrollbar_css
from otp.logic          import normalize, otp_encrypt, otp_decrypt, ALPHABET
from otp.views.left_panel  import LeftPanel
from otp.views.right_panel import RightPanel


STEP_DELAY_MS = 1400   # ms per letter in automatic step-by-step


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("One-Time Pad — Cifrado Educativo")
        self.resize(1020, 720)
        self.setMinimumSize(840, 580)

        # State
        self._steps  = []
        self._idx    = 0
        self._mode   = "cifrar"
        self._timer  = QTimer(self)
        self._timer.timeout.connect(self._tick)

        self._build_ui()
        self._connect_signals()
        self._apply_palette()

    # ── UI construction ───────────────────────────────────────────────────────
    def _build_ui(self):
        root = QWidget()
        self.setCentralWidget(root)

        root_lay = QVBoxLayout(root)
        root_lay.setContentsMargins(28, 20, 28, 20)
        root_lay.setSpacing(16)

        root_lay.addWidget(self._make_header())

        body = QHBoxLayout()
        body.setSpacing(18)

        self._left  = LeftPanel()
        self._right = RightPanel()
        body.addLayout(self._left,  40)
        body.addLayout(self._right, 60)

        root_lay.addLayout(body, 1)

    def _make_header(self) -> QFrame:
        f = QFrame()
        f.setFixedHeight(54)
        f.setStyleSheet(f"""
            background: {SURF};
            border: 1px solid {BORDER};
            border-radius: 14px;
        """)
        row = QHBoxLayout(f)
        row.setContentsMargins(20, 0, 20, 0)

        icon = QLabel("⚙")
        icon.setStyleSheet(f"font-size:24px; color:{BLUE};")
        row.addWidget(icon)

        title = QLabel("One-Time Pad")
        title.setStyleSheet(f"font-size:17px; font-weight:600; color:{T1}; font-family:{FUI};")
        row.addWidget(title)

        sep = QLabel("·")
        sep.setStyleSheet(f"font-size:14px; color:{T3}; margin: 0 4px;")
        row.addWidget(sep)

        sub = QLabel("Alfabeto español 27 letras  ·  C = (M + K) mod 27  ·  M = (C − K) mod 27")
        sub.setStyleSheet(f"font-size:12px; color:{T3}; font-family:{FUI};")
        row.addWidget(sub)
        row.addStretch()
        return f

    def _apply_palette(self):
        self.setStyleSheet(f"""
            QMainWindow, QWidget {{
                background: {BG};
                color: {T1};
                font-family: {FUI};
            }}
            {scrollbar_css()}
        """)

    # ── Signal wiring ─────────────────────────────────────────────────────────
    def _connect_signals(self):
        L = self._left
        L.msg_field.textChanged.connect(self._on_text_changed)
        L.key_field.textChanged.connect(self._on_text_changed)
        L.btn_encrypt.clicked.connect(self._encrypt)
        L.btn_decrypt.clicked.connect(self._decrypt)
        L.btn_random_key.clicked.connect(self._random_key)

    # ── Input validation & helpers ────────────────────────────────────────────
    def _on_text_changed(self):
        m  = normalize(self._left.msg_field.text())
        k  = normalize(self._left.key_field.text())
        ml, kl = len(m), len(k)
        ok = ml == kl and ml > 0
        color = "#34C759" if ok else ("#FF3B30" if ml > 0 and kl > 0 and ml != kl else T3)
        self._left.len_lbl.setText(f"{ml} / {kl} letras")
        self._left.len_lbl.setStyleSheet(f"font-size:11px; color:{color}; font-family:{FUI};")

    def _inputs(self):
        return (normalize(self._left.msg_field.text()),
                normalize(self._left.key_field.text()))

    def _validate(self, m, k) -> bool:
        if not m or not k:
            self._log("Ingresa mensaje y clave.")
            return False
        if len(m) != len(k):
            self._log(f"El mensaje ({len(m)} letras) y la clave ({len(k)} letras) deben tener el mismo largo.")
            return False
        return True

    def _log(self, text: str):
        self._left.log_box.append(text)

    # ── Cipher actions ────────────────────────────────────────────────────────
    def _encrypt(self): self._start("cifrar")
    def _decrypt(self): self._start("descifrar")

    def _start(self, mode: str):
        # Stop any running animation
        if self._timer.isActive():
            self._timer.stop()
            self._left.gear.stop()

        m, k = self._inputs()
        if not self._validate(m, k):
            return

        self._mode = mode
        if mode == "cifrar":
            _, self._steps = otp_encrypt(m, k)
            self._left.mode_pill.set_blue("CIFRANDO")
        else:
            _, self._steps = otp_decrypt(m, k)
            self._left.mode_pill.set_green("DESCIFRANDO")

        # Reset UI
        self._idx = 0
        self._right.table.reset()
        self._left.result_lbl.setText("—")
        self._right.prog_lbl.setText(f"0 / {len(self._steps)}")
        self._left.gear.reset()
        self._left.gear.start()
        self._left.log_box.clear()
        self._log(f"Iniciando {'cifrado' if mode == 'cifrar' else 'descifrado'}: {m} {'+'if mode=='cifrar' else '−'} {k}")

        self._timer.start(STEP_DELAY_MS)

    def _tick(self):
        """Called every STEP_DELAY_MS: processes one letter."""
        if self._idx >= len(self._steps):
            # All done
            self._timer.stop()
            self._left.gear.stop()
            out = "".join(s["c_ch"] for s in self._steps)
            self._left.result_lbl.setText(out)
            done = "CIFRADO" if self._mode == "cifrar" else "DESCIFRADO"
            if self._mode == "cifrar":
                self._left.mode_pill.set_blue(done)
            else:
                self._left.mode_pill.set_green(done)
            self._left.gear.set_info("", "✓ Listo", out)
            self._right.prog_lbl.setText(f"{len(self._steps)} / {len(self._steps)}")
            self._log(f"✓ Resultado final: {out}  (haz clic sobre el resultado para copiar)")
            return

        s   = self._steps[self._idx]
        sym = s["op"]
        n   = self._idx + 1
        total = len(self._steps)
        step_str = f"Paso {n} / {total}"
        op_str   = (f"{s['m_ch']}({s['m_n']}) {sym} {s['k_ch']}({s['k_n']}) "
                    f"= {s['raw']}  mod 27 = {s['result']}  →  {s['c_ch']}")

        # Update gear
        self._left.gear.set_info(step=step_str, op=op_str, letter=s["c_ch"])

        # Update log box
        self._log(f"—\n{step_str}\n{op_str}")

        # Drop row into table
        self._right.table.drop_row(s, active=True)
        self._right.prog_lbl.setText(f"{n} / {total}")

        # Partial result with dot placeholders
        partial = "".join(x["c_ch"] for x in self._steps[: n])
        dots    = "·" * (total - n)
        self._left.result_lbl.setText(partial + dots)

        self._idx += 1

    def _random_key(self):
        m = normalize(self._left.msg_field.text())
        if not m:
            self._log("Ingresa un mensaje primero para saber el largo de la clave.")
            return
        self._left.log_box.clear()
        self._log("Generando clave aleatoria...")
        k = "".join(random.choice(ALPHABET) for _ in range(len(m)))
        self._left.key_field.setText(k)
        self._log(f"Nueva clave: {k}")
