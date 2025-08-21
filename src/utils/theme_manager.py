"""
Theme Manager
Handles application theming and styling
"""

from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QPalette, QColor
from PyQt6.QtCore import Qt

class ThemeManager:
    """Manages application themes"""
    
    @staticmethod
    def apply_theme(app: QApplication, theme_name: str):
        """Apply theme to application"""
        if theme_name == "dark":
            ThemeManager.apply_dark_theme(app)
        elif theme_name == "light":
            ThemeManager.apply_light_theme(app)
        else:
            ThemeManager.apply_auto_theme(app)
            
    @staticmethod
    def apply_dark_theme(app: QApplication):
        """Apply dark theme"""
        palette = QPalette()
        
        # Window colors
        palette.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
        
        # Base colors (input backgrounds)
        palette.setColor(QPalette.ColorRole.Base, QColor(25, 25, 25))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor(53, 53, 53))
        
        # Text colors
        palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 0, 0))
        
        # Button colors
        palette.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
        
        # Highlight colors
        palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(0, 0, 0))
        
        app.setPalette(palette)
        app.setStyleSheet(ThemeManager.get_dark_stylesheet())
        
    @staticmethod
    def apply_light_theme(app: QApplication):
        """Apply light theme"""
        app.setPalette(QApplication.style().standardPalette())
        app.setStyleSheet(ThemeManager.get_light_stylesheet())
        
    @staticmethod
    def apply_auto_theme(app: QApplication):
        """Apply theme based on system preferences"""
        # For now, default to dark theme
        ThemeManager.apply_dark_theme(app)
        
    @staticmethod
    def get_dark_stylesheet():
        """Get dark theme stylesheet"""
        return """
        QTabWidget::pane {
            border: 1px solid #444;
            background-color: #353535;
        }
        
        QTabBar::tab {
            background-color: #555;
            color: white;
            padding: 8px 16px;
            margin-right: 2px;
        }
        
        QTabBar::tab:selected {
            background-color: #2a82da;
        }
        
        QGroupBox {
            font-weight: bold;
            border: 2px solid #555;
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
        }
        
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
        }
        
        QPushButton {
            background-color: #555;
            border: 1px solid #777;
            padding: 5px;
            border-radius: 3px;
        }
        
        QPushButton:hover {
            background-color: #666;
        }
        
        QPushButton:pressed {
            background-color: #2a82da;
        }
        
        QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox, QComboBox {
            background-color: #222;
            border: 1px solid #555;
            padding: 3px;
            border-radius: 3px;
        }
        
        QSlider::groove:horizontal {
            border: 1px solid #444;
            height: 8px;
            background: #222;
            margin: 2px 0;
            border-radius: 4px;
        }
        
        QSlider::handle:horizontal {
            background: #2a82da;
            border: 1px solid #555;
            width: 18px;
            margin: -2px 0;
            border-radius: 9px;
        }
        
        QProgressBar {
            border: 1px solid #555;
            border-radius: 5px;
            text-align: center;
        }
        
        QProgressBar::chunk {
            background-color: #2a82da;
            border-radius: 4px;
        }
        """
        
    @staticmethod
    def get_light_stylesheet():
        """Get light theme stylesheet"""
        return """
        QTabWidget::pane {
            border: 1px solid #ccc;
            background-color: white;
        }
        
        QTabBar::tab {
            background-color: #f0f0f0;
            color: black;
            padding: 8px 16px;
            margin-right: 2px;
            border: 1px solid #ccc;
            border-bottom: none;
        }
        
        QTabBar::tab:selected {
            background-color: white;
            border-bottom: 1px solid white;
        }
        
        QGroupBox {
            font-weight: bold;
            border: 2px solid #ccc;
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
        }
        
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
        }
        """