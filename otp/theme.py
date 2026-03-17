"""
otp/theme.py — Design tokens: Apple-inspired dark palette.
Single source of truth for all colors, fonts, and spacing.
"""

# ── Background layers ─────────────────────────────────────────────────────────
BG        = "#111114"   # App background — deep near-black
SURF      = "#1C1C20"   # Card / panel surface
SURF2     = "#26262B"   # Input / secondary surface
SURF3     = "#313137"   # Hover / pressed surface

# ── Borders ───────────────────────────────────────────────────────────────────
BORDER    = "#2E2E34"   # Subtle separator
BORDER2   = "#3A3A42"   # Slightly stronger border

# ── Typography ────────────────────────────────────────────────────────────────
T1        = "#F0F0F5"   # Primary text   — near-white
T2        = "#8E8E99"   # Secondary text — muted grey
T3        = "#48484F"   # Tertiary / placeholder

# ── Accent colors (used sparingly) ───────────────────────────────────────────
BLUE      = "#3B82F6"   # Vivid blue — primary action
BLUE_BG   = "#1a2a4a"   # Blue tinted dark background
GREEN     = "#34D399"   # Emerald green — success
GREEN_BG  = "#0d2a1e"   # Green tinted dark background
AMBER     = "#FBBF24"   # Amber — highlight value
RED       = "#F87171"   # Soft red — error

# ── Fonts ─────────────────────────────────────────────────────────────────────
FUI   = "'Segoe UI', 'SF Pro Display', 'Helvetica Neue', Arial, sans-serif"
FMONO = "'SF Mono', 'Consolas', 'Courier New', monospace"

# ── Shared component styles ───────────────────────────────────────────────────
def card_css(radius: int = 16) -> str:
    return f"""
        background: {SURF};
        border: 1px solid {BORDER};
        border-radius: {radius}px;
    """


def scrollbar_css() -> str:
    return f"""
        QScrollBar:vertical {{
            background: {BG}; width: 5px; border-radius: 2px;
        }}
        QScrollBar::handle:vertical {{
            background: {SURF2}; border-radius: 2px; min-height: 24px;
        }}
        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical {{ height: 0; }}
        QScrollBar:horizontal {{
            background: {BG}; height: 5px; border-radius: 2px;
        }}
        QScrollBar::handle:horizontal {{
            background: {SURF2}; border-radius: 2px; min-width: 24px;
        }}
        QScrollBar::add-line:horizontal,
        QScrollBar::sub-line:horizontal {{ width: 0; }}
    """
