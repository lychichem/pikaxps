"""Application themes: shared palettes and stylesheet."""
from __future__ import annotations

import sys

from PySide6.QtCore import QSettings
from PySide6.QtGui import QColor, QFont, QPalette
from PySide6.QtWidgets import QApplication

THEMES = {
    "light": {
        "accent": "#2563eb", "accent_dark": "#1d4ed8",
        "bg": "#f3f4f7", "panel": "#ffffff", "border": "#dde2ea",
        "text": "#1e2a3a", "subtle": "#5b6b7e", "selection": "#dbe7fe",
        "selection_text": "#1e2a3a", "alternate": "#f7f9fc",
        "placeholder": "#9aa7b8", "tooltip_bg": "#243042", "tooltip_text": "#f3f6fb",
        "button_hover": "#f0f4fb", "button_hover_border": "#c4cfde",
        "button_pressed": "#e4ebf7", "disabled": "#9aa7b8",
        "item_hover": "#eef2f8", "grid": "#eef1f6",
        "scrollbar": "#c6cfdc", "scrollbar_hover": "#aab7c9",
        "note_bg": "#f0f4fb", "plot_bg": "#ffffff", "plot_axis": "#c2ccd9",
        "plot_data": "#7a8aa0", "plot_dim": "#d4dae3", "plot_bg_line": "#888888",
        "plot_zero": "#aaaaaa", "plot_envelope": "#000000", "plot_label": "#5b6b7e",
        "plot_title": "#1e2a3a", "plot_guide": "#cc6600",
        "plot_range": "#00880088", "plot_range_hover": "#00bb00",
    },
    "dark": {
        "accent": "#7ab1ff", "accent_dark": "#5798f5",
        "bg": "#171b22", "panel": "#222832", "border": "#3a4351",
        "text": "#e4e9f0", "subtle": "#a6b1c0", "selection": "#334b6b",
        "selection_text": "#f3f6fb", "alternate": "#282f3a",
        "placeholder": "#8491a2", "tooltip_bg": "#111720", "tooltip_text": "#f3f6fb",
        "button_hover": "#303a48", "button_hover_border": "#526174",
        "button_pressed": "#394657", "disabled": "#788596",
        "item_hover": "#303a48", "grid": "#343e4c",
        "scrollbar": "#4b5666", "scrollbar_hover": "#647286",
        "note_bg": "#2b3542", "plot_bg": "#1b2028", "plot_axis": "#667386",
        "plot_data": "#c1cad6", "plot_dim": "#576272", "plot_bg_line": "#a9b5c4",
        "plot_zero": "#7e8a9a", "plot_envelope": "#f3f5f8", "plot_label": "#c1cad6",
        "plot_title": "#e4e9f0", "plot_guide": "#f0a45b",
        "plot_range": "#63c17499", "plot_range_hover": "#8be09a",
    },
}


def theme_preference() -> str:
    value = QSettings("xpsfit", "PikaXPS").value("theme", "system")
    return value if value in (*THEMES, "system") else "system"


def system_theme() -> str:
    """Return the OS application color preference, defaulting to light."""
    if sys.platform == "win32":
        import winreg

        key_path = r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as key:
                for value_name in ("AppsUseLightTheme", "SystemUsesLightTheme"):
                    try:
                        value, _ = winreg.QueryValueEx(key, value_name)
                    except OSError:
                        continue
                    return "light" if value else "dark"
        except OSError:
            pass
    return "light"


def current_theme() -> str:
    preference = theme_preference()
    return system_theme() if preference == "system" else preference


def set_theme(mode: str) -> None:
    if mode not in (*THEMES, "system"):
        raise ValueError(f"Unknown theme: {mode}")
    QSettings("xpsfit", "PikaXPS").setValue("theme", mode)


def theme_colors(mode: str | None = None) -> dict[str, str]:
    return THEMES[mode or current_theme()]


def _stylesheet(c: dict[str, str]) -> str:
    ACCENT, ACCENT_DARK = c["accent"], c["accent_dark"]
    BG, PANEL, BORDER = c["bg"], c["panel"], c["border"]
    TEXT, TEXT_SUBTLE, SELECTION_BG = c["text"], c["subtle"], c["selection"]
    return f"""
* {{
    color: {TEXT};
}}
QMainWindow, QDialog {{ background: {BG}; }}
QToolTip {{
    background: {c["tooltip_bg"]};
    color: {c["tooltip_text"]};
    border: none; padding: 6px 9px; font-size: 12px;
}}
QDockWidget {{ titlebar-close-icon: none; titlebar-normal-icon: none; font-weight: 600; color: {TEXT_SUBTLE}; }}
QDockWidget::title {{ padding: 7px 12px 5px 12px; background: {BG}; text-transform: uppercase; }}
QTabWidget::pane {{ border: 1px solid {BORDER}; border-radius: 8px; background: {PANEL}; top: -1px; }}
QTabBar::tab {{
    background: transparent; padding: 7px 14px; margin-right: 2px; color: {TEXT_SUBTLE};
    border: none; border-bottom: 2px solid transparent; font-weight: 600;
}}
QTabBar::tab:selected {{ color: {ACCENT}; border-bottom: 2px solid {ACCENT}; }}
QTabBar::tab:hover:!selected {{ color: {TEXT}; }}
QComboBox, QLineEdit, QSpinBox, QDoubleSpinBox {{
    background: {PANEL}; border: 1px solid {BORDER}; border-radius: 6px;
    padding: 4px 8px; min-height: 20px; selection-background-color: {SELECTION_BG};
    selection-color: {c["selection_text"]};
}}
QComboBox:focus, QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{ border: 1.5px solid {ACCENT}; }}
QComboBox::drop-down {{ border: none; width: 22px; }}
QComboBox QAbstractItemView {{
    background: {PANEL}; border: 1px solid {BORDER}; border-radius: 6px;
    selection-background-color: {SELECTION_BG}; selection-color: {c["selection_text"]}; padding: 4px;
}}
QPushButton {{
    background: {PANEL}; border: 1px solid {BORDER}; border-radius: 6px;
    padding: 5px 14px; min-height: 20px;
}}
QPushButton:hover {{ background: {c["button_hover"]}; border-color: {c["button_hover_border"]}; }}
QPushButton:pressed {{ background: {c["button_pressed"]}; }}
QPushButton:disabled {{ color: {c["disabled"]}; background: {BG}; }}
QPushButton#primary {{
    background: {ACCENT}; border: 1px solid {ACCENT_DARK}; color: {c["selection_text"]};
    font-weight: 600; padding: 5px 18px;
}}
QPushButton#primary:hover {{ background: {ACCENT_DARK}; }}
QListWidget, QTreeWidget, QTableWidget {{
    background: {PANEL}; alternate-background-color: {c["alternate"]};
    border: 1px solid {BORDER}; border-radius: 8px; padding: 2px; outline: 0;
}}
QListWidget::item {{ padding: 7px 10px; border-radius: 6px; margin: 1px 2px; }}
QTreeWidget::item {{ padding: 5px 4px; }}
QListWidget::item:selected, QTreeWidget::item:selected {{ background: {SELECTION_BG}; color: {c["selection_text"]}; }}
QTableWidget::item:selected {{
    background: transparent; color: {TEXT}; border-top: 2.5px solid {ACCENT}; border-bottom: 2.5px solid {ACCENT};
}}
QListWidget::item:hover:!selected, QTreeWidget::item:hover:!selected {{ background: {c["item_hover"]}; }}
QHeaderView::section {{
    background: {PANEL}; color: {TEXT_SUBTLE}; font-weight: 600; border: none;
    border-bottom: 1.5px solid {BORDER}; padding: 6px 8px;
}}
QTableWidget {{ gridline-color: {c["grid"]}; }}
QTableCornerButton::section {{ background: {PANEL}; border: none; border-bottom: 1.5px solid {BORDER}; }}
QGraphicsView {{ border: 1px solid {BORDER}; border-radius: 8px; background: {PANEL}; }}
QTextBrowser {{ background: {PANEL}; border: 1px solid {BORDER}; border-radius: 8px; padding: 10px 14px; }}
QGroupBox {{
    border: 1px solid {BORDER}; border-radius: 8px; margin-top: 10px; padding-top: 6px;
    background: {PANEL}; font-weight: 600;
}}
QGroupBox::title {{ subcontrol-origin: margin; left: 10px; padding: 0 4px; color: {TEXT_SUBTLE}; }}
QStatusBar {{ background: {BG}; color: {TEXT_SUBTLE}; }}
QMenuBar {{ background: {BG}; }}
QMenuBar::item:selected {{ background: {SELECTION_BG}; border-radius: 4px; }}
QMenu {{ background: {PANEL}; border: 1px solid {BORDER}; border-radius: 8px; padding: 4px; }}
QMenu::item {{ padding: 6px 24px 6px 14px; border-radius: 5px; }}
QMenu::item:selected {{ background: {SELECTION_BG}; }}
QScrollBar:vertical {{ background: transparent; width: 11px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: {c["scrollbar"]}; border-radius: 4px; min-height: 30px; }}
QScrollBar::handle:vertical:hover {{ background: {c["scrollbar_hover"]}; }}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
QScrollBar:horizontal {{ background: transparent; height: 11px; margin: 2px; }}
QScrollBar::handle:horizontal {{ background: {c["scrollbar"]}; border-radius: 4px; min-width: 30px; }}
QLabel[class="subtle"] {{ color: {TEXT_SUBTLE}; font-size: 12px; }}
QLabel[class="note"] {{
    color: {TEXT_SUBTLE}; font-size: 12px; background: {c["note_bg"]};
    border: 1px solid {BORDER}; border-radius: 6px; padding: 7px 10px;
}}
"""


def apply_theme(app: QApplication, mode: str | None = None) -> str:
    mode = mode or current_theme()
    if mode == "system":
        mode = system_theme()
    if mode not in THEMES:
        raise ValueError(f"Unknown theme: {mode}")
    c = THEMES[mode]
    app.setStyle("Fusion")
    pal = QPalette()
    pal.setColor(QPalette.ColorRole.Window, QColor(c["bg"]))
    pal.setColor(QPalette.ColorRole.Base, QColor(c["panel"]))
    pal.setColor(QPalette.ColorRole.AlternateBase, QColor(c["alternate"]))
    pal.setColor(QPalette.ColorRole.Text, QColor(c["text"]))
    pal.setColor(QPalette.ColorRole.WindowText, QColor(c["text"]))
    pal.setColor(QPalette.ColorRole.ButtonText, QColor(c["text"]))
    pal.setColor(QPalette.ColorRole.Button, QColor(c["panel"]))
    pal.setColor(QPalette.ColorRole.Highlight, QColor(c["selection"]))
    pal.setColor(QPalette.ColorRole.HighlightedText, QColor(c["selection_text"]))
    pal.setColor(QPalette.ColorRole.Link, QColor(c["accent"]))
    pal.setColor(QPalette.ColorRole.PlaceholderText, QColor(c["placeholder"]))
    pal.setColor(QPalette.ColorRole.ToolTipBase, QColor(c["tooltip_bg"]))
    pal.setColor(QPalette.ColorRole.ToolTipText, QColor(c["tooltip_text"]))
    app.setPalette(pal)
    font = QFont()
    font.setPointSize(13)
    app.setFont(font)
    app.setStyleSheet(_stylesheet(c))
    app.setProperty("xpsfitTheme", mode)
    return mode
