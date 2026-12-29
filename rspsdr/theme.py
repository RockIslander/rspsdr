"""The window's colour schemes.

Eleven of them, in one table, so that a colour is never written down twice: the
palette the widgets are filled from, the stylesheet the controls are styled
with, the plots' own pens and backgrounds, and the handful of labels that used
to carry a hard-coded hex value each.  ``rspsdr/ui.py`` is what puts one on the
application (see :func:`rspsdr.ui.apply_theme`); this module is the table.

Two things are deliberate here.

* **Nothing imports Qt.**  A theme is data and the stylesheet is text, so the
  suite can check that every scheme is complete, that every colour parses, and
  that the stylesheet built from it is balanced and mentions every colour,
  without a display, a style or a QApplication -- the same reason
  ``rspsdr/smeter.py`` is separate from the widget that draws its needle.
* **A theme is always complete.**  :func:`palette` fills anything a scheme does
  not state from the default, so a half-written or unknown name still gives a
  window that can be drawn rather than a KeyError out of a paint event.
"""

from __future__ import annotations

# Every field a scheme is made of.  Anything drawn from a theme reads one of
# these, which is what keeps "add a colour" a one-line change in each scheme
# instead of a hunt through the window.
KEYS = (
    "window",        # the window behind everything
    "panel",         # a raised area: the FT8 strip, a button, a header row
    "field",         # inputs: combo boxes, spin boxes, the decode table
    "text",          # ordinary text
    "muted",         # secondary text: the tagline, the device, the readouts
    "bright",        # the loudest text there is: the application's name
    "accent",        # the spectrum trace, the band label, current state
    "peak",          # the spectrum's peak-hold trace
    "marker",        # the tuned-frequency marker and the passband edge
    "band",          # the passband the demodulator is using, as a wash
    "grid",          # plot grid, axis lines and tick marks
    "grid_alpha",    # how strongly that grid is drawn (a number, not a colour)
    "plot",          # the plots' own background
    "border",        # outlines and separators
    "run",           # the Start button, and the Stop hover
    "run_hover",
    "stop",
    "stop_hover",
    "error",         # a message that is a complaint
    "highlight",     # selection and pressed state
    "highlight_text",
)

THEMES: dict[str, dict[str, str | float]] = {
    # The default: the SDRME-style charcoal deck with a single warm amber
    # accent, matching the orange frequency display and needle meter.  The
    # plot stays near-black so the waterfall keeps its full contrast.
    "sdrme": {
        "window": "#17191c", "panel": "#23262a", "field": "#1b1e22",
        "text": "#e6e8ea", "muted": "#9aa0a6", "bright": "#ffffff",
        "accent": "#ffa31a", "peak": "#ffd166", "marker": "#ff6b4a",
        "band": "#3f8f5a", "grid": "#4a5058", "grid_alpha": 0.22,
        "plot": "#0e1012", "border": "#3a3f45",
        "run": "#2e8b57", "run_hover": "#39a86b",
        "stop": "#b33a2b", "stop_hover": "#cc4937",
        "error": "#ff9a85", "highlight": "#4a3410",
        "highlight_text": "#ffe2b0",
    },
    # The original default: near-black blue with a cyan trace.  Everything it
    # paints was either in the source already or one shade of it.
    "night": {
        "window": "#0b0e13", "panel": "#151d27", "field": "#0f151d",
        "text": "#dbe6f0", "muted": "#7f97ab", "bright": "#e9f5ff",
        "accent": "#7fe7ff", "peak": "#ffd166", "marker": "#ff5f6d",
        "band": "#28c878", "grid": "#5b7b93", "grid_alpha": 0.18,
        "plot": "#0a0c10", "border": "#2a3644",
        "run": "#1d7a46", "run_hover": "#249155",
        "stop": "#a03030", "stop_hover": "#c03a3a",
        "error": "#ffb0a0", "highlight": "#1f5d7a",
        "highlight_text": "#eaf6ff",
    },
    # Deep indigo rather than blue-black: the night scheme's cooler cousin,
    # with a lavender trace that reads as its own colour on the same plot.
    "midnight": {
        "window": "#0d1024", "panel": "#181d3a", "field": "#111530",
        "text": "#e2e6ff", "muted": "#9099cc", "bright": "#f4f6ff",
        "accent": "#a9b2ff", "peak": "#ffd479", "marker": "#ff7595",
        "band": "#5b8fd8", "grid": "#5a6496", "grid_alpha": 0.22,
        "plot": "#080a18", "border": "#2c3560",
        "run": "#2a6f4f", "run_hover": "#348a61",
        "stop": "#9c3a45", "stop_hover": "#b84a55",
        "error": "#ff9aa6", "highlight": "#3a4a8f",
        "highlight_text": "#eef1ff",
    },
    # Deep water: teal-black panels and an aqua trace, with a warm peak-hold
    # so the two traces never read as one.
    "ocean": {
        "window": "#06141a", "panel": "#0c2229", "field": "#081b22",
        "text": "#d8eef2", "muted": "#7fa9b0", "bright": "#eefcff",
        "accent": "#2fd6c9", "peak": "#ffd479", "marker": "#ff6f6f",
        "band": "#2f9e8f", "grid": "#3f7180", "grid_alpha": 0.20,
        "plot": "#04100f", "border": "#1e4650",
        "run": "#0f7a5c", "run_hover": "#159471",
        "stop": "#9c3838", "stop_hover": "#b84848",
        "error": "#ffa08f", "highlight": "#1b5563",
        "highlight_text": "#eafcff",
    },
    # Dark plum with a bright violet trace; the peak and the marker keep warm
    # colours, so the trace is the only purple thing on the plot.
    "violet": {
        "window": "#120a1c", "panel": "#1e112b", "field": "#170d23",
        "text": "#ecdff7", "muted": "#a98bc2", "bright": "#fbf2ff",
        "accent": "#c77dff", "peak": "#ffd479", "marker": "#ff7a9a",
        "band": "#8a5cf0", "grid": "#6a4a85", "grid_alpha": 0.22,
        "plot": "#0a0512", "border": "#3a2450",
        "run": "#2a7a52", "run_hover": "#348f61",
        "stop": "#9c3a48", "stop_hover": "#b84a58",
        "error": "#ffa0b0", "highlight": "#4a2d6e",
        "highlight_text": "#f6ecff",
    },
    # An old valve set: a black dial with amber markings, which is also the
    # colour of the meter face it goes with.  The Start and Stop buttons keep
    # their green and red -- they say what they do -- but dimmed to sit under
    # the amber.
    "amber": {
        "window": "#120d08", "panel": "#1d1610", "field": "#171009",
        "text": "#f2dcb2", "muted": "#b08d55", "bright": "#ffeccb",
        "accent": "#ffb144", "peak": "#ffe08a", "marker": "#ff6a3d",
        "band": "#d99a3a", "grid": "#8a6a3a", "grid_alpha": 0.20,
        "plot": "#0a0705", "border": "#4a3823",
        "run": "#2f6b28", "run_hover": "#3d8734",
        "stop": "#a03020", "stop_hover": "#c03a28",
        "error": "#ff9a70", "highlight": "#5a3c12",
        "highlight_text": "#fff2d8",
    },
    # A green-phosphor display.  The only scheme whose trace is bright enough
    # to be read as glow rather than as a line.
    "phosphor": {
        "window": "#04100a", "panel": "#0a1c12", "field": "#06150e",
        "text": "#bdf5cd", "muted": "#5f9a72", "bright": "#dcffe6",
        "accent": "#4dff88", "peak": "#d9ff7a", "marker": "#ff5f6d",
        "band": "#34c46a", "grid": "#2e6b45", "grid_alpha": 0.20,
        "plot": "#030a06", "border": "#1d4a2c",
        "run": "#218a46", "run_hover": "#2aa957",
        "stop": "#8f3230", "stop_hover": "#ad3d3a",
        "error": "#ffb0a0", "highlight": "#17512f",
        "highlight_text": "#e6ffee",
    },
    # Neutral grey with one soft blue accent: the least amount of colour that
    # still separates the trace from the grid, for a long evening or a colour
    # display that is already loud.
    "slate": {
        "window": "#16181b", "panel": "#1f2327", "field": "#191d21",
        "text": "#e0e4e8", "muted": "#8a939c", "bright": "#f3f6f9",
        "accent": "#8fc7e8", "peak": "#e6c88f", "marker": "#e0705f",
        "band": "#6fae8f", "grid": "#6b757e", "grid_alpha": 0.20,
        "plot": "#111417", "border": "#343b42",
        "run": "#2f6b46", "run_hover": "#3a8154",
        "stop": "#8a3a34", "stop_hover": "#a5483f",
        "error": "#f0a094", "highlight": "#38505f",
        "highlight_text": "#eef3f7",
    },
    # No hue at all beyond the marker: black, white and greys, for a display
    # that is already showing colour elsewhere -- or for eyes that want the
    # trace, the grid and nothing else.
    "mono": {
        "window": "#0d0d0d", "panel": "#1a1a1a", "field": "#141414",
        "text": "#e8e8e8", "muted": "#9a9a9a", "bright": "#ffffff",
        "accent": "#f2f2f2", "peak": "#cfcfcf", "marker": "#ff5a5a",
        "band": "#8a8a8a", "grid": "#6a6a6a", "grid_alpha": 0.18,
        "plot": "#060606", "border": "#3a3a3a",
        "run": "#3f6b4f", "run_hover": "#4c8060",
        "stop": "#7a3a3a", "stop_hover": "#944646",
        "error": "#ff9a9a", "highlight": "#4a4a4a",
        "highlight_text": "#ffffff",
    },
    # Light, for a bright room, a laptop outdoors or a projector.  The trace
    # is a saturated blue rather than the pale cyan of the dark schemes: on a
    # white plot area a pale trace is the one thing that cannot be read.
    "daylight": {
        "window": "#eef1f5", "panel": "#e2e8ee", "field": "#ffffff",
        "text": "#1c2430", "muted": "#5b6b7c", "bright": "#0b3c78",
        "accent": "#1060c0", "peak": "#b3541e", "marker": "#c62828",
        "band": "#2f8f5f", "grid": "#7b8b9c", "grid_alpha": 0.30,
        "plot": "#f7f9fb", "border": "#b9c4d0",
        "run": "#1d7a46", "run_hover": "#249155",
        "stop": "#a03030", "stop_hover": "#c03a3a",
        "error": "#b3261e", "highlight": "#c3daf7",
        "highlight_text": "#0e2038",
    },
    # Warm light, like a chart on cream paper.  Dark sepia ink and a burnt
    # orange trace keep Daylight's contrast without its blue cast.
    "paper": {
        "window": "#f2ece1", "panel": "#e7dfd0", "field": "#fffdf7",
        "text": "#2b2620", "muted": "#6f6455", "bright": "#402d14",
        "accent": "#9a4a00", "peak": "#7a5a00", "marker": "#b3261e",
        "band": "#3f7a5a", "grid": "#b9ab93", "grid_alpha": 0.35,
        "plot": "#fbf7ee", "border": "#cbbfa9",
        "run": "#2f6b46", "run_hover": "#3a8154",
        "stop": "#a03030", "stop_hover": "#b84040",
        "error": "#a3261e", "highlight": "#ddd0b8",
        "highlight_text": "#3a2f1d",
    },
}

# The order they are offered in: the default first, then alike-to-unlike, dark
# before light.
ORDER = ("sdrme", "night", "midnight", "ocean", "violet", "amber",
         "phosphor", "slate", "mono", "paper", "daylight")
DEFAULT = "sdrme"

# What the list shows: a name, and what to expect from it.
LABELS: dict[str, tuple[str, str]] = {
    "sdrme": ("SDRME", "charcoal deck with an amber frequency display"),
    "night": ("Night", "near-black blue with a cyan trace"),
    "midnight": ("Midnight", "deep indigo with a lavender trace"),
    "ocean": ("Ocean", "deep sea teal with an aqua trace"),
    "violet": ("Violet", "dark plum with a bright violet trace"),
    "amber": ("Amber", "a valve set: black dial, amber markings"),
    "phosphor": ("Phosphor", "green cathode-ray glow"),
    "slate": ("Slate", "neutral grey with one soft blue accent"),
    "mono": ("Mono", "high-contrast black, white and grey"),
    "paper": ("Paper", "warm light: sepia ink on cream"),
    "daylight": ("Daylight", "light -- for a bright room or a projector"),
}


def names() -> tuple[str, ...]:
    """Every scheme on offer, in the order they should be listed."""
    return ORDER


def label(name: str) -> str:
    """The name a user sees for a scheme."""
    found = LABELS.get(name)
    return found[0] if found else name.capitalize()


def note(name: str) -> str:
    """One line describing a scheme, for a tooltip."""
    found = LABELS.get(name)
    return found[1] if found else ""


def palette(name: str) -> dict[str, str | float]:
    """A scheme by name, complete, with the default filled in behind it.

    An unknown name is not an error: it gives the default scheme, which is
    what a settings file written by a newer version, or hand-edited, deserves
    -- one wrong setting rather than a window that will not open.
    """
    base = dict(THEMES[DEFAULT])
    base.update(THEMES.get(name, {}))
    return base


def rgb(colour: str) -> tuple[int, int, int]:
    """``"#7fe7ff"`` as the three bytes Qt wants for a brush or a pen."""
    text = colour.lstrip("#")
    return (int(text[0:2], 16), int(text[2:4], 16), int(text[4:6], 16))


def shade(colour: str, factor: int) -> str:
    """A colour lightened (factor > 0) or darkened (factor < 0)."""
    r, g, b = rgb(colour)
    if factor >= 0:
        f = factor / 100.0
        r, g, b = (int(v + (255 - v) * f) for v in (r, g, b))
    else:
        f = 1.0 + factor / 100.0
        r, g, b = (int(v * f) for v in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


def blend(a: str, b: str, t: float) -> str:
    """A colour ``t`` of the way from ``a`` to ``b`` (``0`` gives ``a``)."""
    ra, ga, ba = rgb(a)
    rb, gb, bb = rgb(b)
    r, g, bl = (int(round(x + (y - x) * t))
                for x, y in ((ra, rb), (ga, gb), (ba, bb)))
    return f"#{r:02x}{g:02x}{bl:02x}"


def lcd_colours(pal: dict[str, str | float]) -> tuple[str, str, str, str]:
    """The bright panel: gradient top, middle, bottom, and its ink.

    The frequency panel and the two signal meters share this, so the meter
    face is the colour of the frequency panel in every scheme: amber under
    SDRME, cyan under Night, and the rest of the table behind them.
    """
    c = {k: v for k, v in pal.items() if isinstance(v, str)}
    hi = shade(c["accent"], 22)
    lo = shade(c["accent"], -18)
    ink = "#1c1204" if sum(rgb(c["accent"])) > 260 else c["bright"]
    return hi, c["accent"], lo, ink


def meter_face(pal: dict[str, str | float]) -> dict[str, str]:
    """The palette of a signal meter under a scheme, same fields as
    ``smeter.FACES``.  The glass is the frequency panel's gradient, the
    markings its ink, the fill and needle the scheme's marker, and the peak
    marker that ink again so it reads on the lit face."""
    c = {k: v for k, v in pal.items() if isinstance(v, str)}
    hi, mid, lo, ink = lcd_colours(pal)
    marker = c["marker"]
    return {
        "face": mid,
        "face2": hi,
        "face_lo": lo,
        "bezel": c["border"],
        "major": ink,
        "minor": blend(ink, mid, 0.35),
        "number": ink,
        "bar": marker,
        "peak": ink,
        "needle": shade(marker, -40),
        "needle_edge": c["window"],
        "caption": blend(ink, mid, 0.50),
    }


def stylesheet(pal: dict[str, str | float]) -> str:
    """The application-wide Qt style sheet for a scheme.

    Only the controls are styled here; the window, the panels and the plots
    take their colours from the palette ``ui.apply_theme`` installs, which is
    also what tells a Fusion style to draw the rest of the widgets in the
    right shades.  Two rules are worth spelling out:

    * Nothing matches plain ``QWidget``.  A blanket background rule reaches the
      two plots as well, and pyqtgraph draws its own background: the rule won
      over it and the plots came out the colour of the window with the trace
      and the waterfall on top, which looks like a bug and is one.
    * The checkbox, the slider and the table header are styled because the
      platform styles draw those from their own images rather than from the
      palette -- a themed window with a white tick box in the middle of it is
      worse than no theme at all.
    """
    c = {k: v for k, v in pal.items() if isinstance(v, str)}
    # The frequency panel is the one bright surface in the window: a warm
    # gradient derived from the scheme's accent, with dark ink on it.  Light
    # schemes get a pale version of their own accent so the contrast holds.
    lcd_hi, lcd_mid, lcd_lo, lcd_ink = lcd_colours(pal)
    return f"""
QMainWindow, QDialog {{ background: {c['window']}; }}
QStatusBar {{ background: {c['window']}; color: {c['muted']};
              border-top: 1px solid {c['border']}; }}
QStatusBar::item {{ border: none; }}
QLabel {{ background: transparent; color: {c['text']}; }}
QComboBox, QDoubleSpinBox, QSpinBox, QLineEdit {{
    background: {c['field']}; color: {c['text']};
    border: 1px solid {c['border']}; border-radius: 5px; padding: 1px 5px;
    selection-background-color: {c['highlight']};
    selection-color: {c['highlight_text']};
}}
QComboBox:hover, QDoubleSpinBox:hover, QSpinBox:hover {{
    border: 1px solid {c['accent']};
}}
QComboBox:disabled, QDoubleSpinBox:disabled, QSpinBox:disabled {{
    color: {c['muted']};
}}
QComboBox::drop-down {{ border: none; width: 15px; }}
QComboBox QAbstractItemView {{
    background: {c['field']}; color: {c['text']};
    border: 1px solid {c['border']};
    selection-background-color: {c['highlight']};
    selection-color: {c['highlight_text']};
}}
QPushButton {{
    background: {c['panel']}; color: {c['text']};
    border: 1px solid {c['border']}; border-radius: 6px; padding: 4px 10px;
}}
QPushButton:hover {{ border: 1px solid {c['accent']}; }}
QPushButton:checked, QPushButton:pressed {{
    background: {c['highlight']}; color: {c['highlight_text']};
    border: 1px solid {c['accent']};
}}
QPushButton:disabled {{
    color: {c['muted']}; border: 1px solid {c['border']};
}}
QPushButton#modeBtn {{
    background: {c['panel']}; border: 1px solid {c['border']};
    border-radius: 9px; padding: 5px 8px; font-weight: bold;
}}
QPushButton#modeBtn:checked {{
    background: {c['highlight']}; color: {c['highlight_text']};
    border: 1px solid {c['accent']};
}}
QPushButton#pill {{ padding: 2px 7px; border-radius: 9px; }}
QPushButton#foldBtn {{
    background: {c['panel']}; color: {c['accent']};
    border: 1px solid {c['border']}; border-radius: 6px; padding: 4px 10px;
}}
QFrame#topdeck {{
    background: {c['panel']}; border: 1px solid {c['border']};
    border-radius: 8px;
}}
QFrame#freqLcd {{
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 {lcd_hi}, stop:0.55 {lcd_mid}, stop:1 {lcd_lo});
    border: 1px solid {lcd_hi}; border-radius: 9px;
}}
QDoubleSpinBox#freqDial {{
    background: transparent; color: {lcd_ink};
    border: none; padding: 0px 4px; font-weight: bold;
}}
QLabel#dialInfo {{ color: {lcd_ink}; background: transparent; }}
QFrame#sidepane {{
    background: {c['panel']}; border: 1px solid {c['border']};
    border-radius: 6px;
}}
QScrollArea#sidebody {{ background: {c['panel']}; border: none; }}
QFrame#needlebox {{ background: {c['panel']}; border: none; }}
QFrame#meterRow {{
    background: {c['panel']}; border: 1px solid {c['border']};
    border-radius: 6px;
}}
QCheckBox {{ background: transparent; color: {c['text']}; spacing: 5px; }}
QCheckBox:disabled {{ color: {c['muted']}; }}
QCheckBox::indicator {{
    width: 13px; height: 13px; background: {c['field']};
    border: 1px solid {c['border']}; border-radius: 3px;
}}
QCheckBox::indicator:hover {{ border: 1px solid {c['accent']}; }}
QCheckBox::indicator:checked {{
    background: {c['accent']}; border: 1px solid {c['accent']};
}}
QSlider::groove:horizontal {{
    height: 5px; background: {c['field']};
    border: 1px solid {c['border']}; border-radius: 2px;
}}
QSlider::sub-page:horizontal {{
    background: {c['accent']}; border-radius: 2px;
}}
QSlider::handle:horizontal {{
    background: {c['accent']}; width: 11px; margin: -6px 0; border-radius: 5px;
}}
QSlider::handle:horizontal:hover {{ background: {c['bright']}; }}
QHeaderView::section {{
    background: {c['panel']}; color: {c['text']};
    border: none; border-bottom: 1px solid {c['border']}; padding: 2px 5px;
}}
QTableWidget {{
    background: {c['field']}; color: {c['text']};
    border: 1px solid {c['border']}; gridline-color: {c['border']};
}}
QTableWidget::item:selected {{
    background: {c['highlight']}; color: {c['highlight_text']};
}}
QSplitter::handle {{ background: {c['border']}; height: 3px; }}
QScrollBar:vertical {{ background: {c['window']}; width: 10px; margin: 0; }}
QScrollBar::handle:vertical {{
    background: {c['border']}; border-radius: 5px; min-height: 24px;
}}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
QToolTip {{
    background: {c['panel']}; color: {c['text']};
    border: 1px solid {c['border']}; padding: 2px 4px;
}}
"""


def describe() -> str:
    """One line naming the schemes, for ``--check``."""
    return (", ".join(names()) + f" (default {DEFAULT}, "
            f"{len(names())} schemes)")
