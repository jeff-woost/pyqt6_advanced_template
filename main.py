"""
PyQt6 GUI Template - Main Application
Comprehensive template showcasing PyQt6 widgets and capabilities

Author: jeff-woost
Date: 2025-08-20
"""

import sys
import os
from datetime import datetime
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt, QSettings
from PyQt6.QtGui import QIcon

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.main_window import MainWindow
from src.utils.theme_manager import ThemeManager
from src.utils.settings_manager import SettingsManager

class TemplateApplication:
    """Main application controller"""
    
    def __init__(self):
        self.app = None
        self.main_window = None
        self.settings_manager = SettingsManager()
        
    def initialize(self):
        """Initialize the application"""
        # Create Qt Application
        self.app = QApplication(sys.argv)
        self.app.setApplicationName("PyQt6 GUI Template")
        self.app.setApplicationDisplayName("PyQt6 Comprehensive Template")
        self.app.setApplicationVersion("1.0.0")
        self.app.setOrganizationName("jeff-woost")
        self.app.setOrganizationDomain("template.local")
        
        # Set application icon
        if os.path.exists("assets/icons/app_icon.png"):
            self.app.setWindowIcon(QIcon("assets/icons/app_icon.png"))
        
        # Apply theme
        theme = self.settings_manager.get_setting("appearance/theme", "dark")
        ThemeManager.apply_theme(self.app, theme)
        
        # Create main window
        self.main_window = MainWindow(self.settings_manager)
        
        # Load settings
        self.load_application_settings()
        
    def load_application_settings(self):
        """Load application settings"""
        # Restore window geometry
        geometry = self.settings_manager.get_setting("window/geometry")
        if geometry:
            self.main_window.restoreGeometry(geometry)
        else:
            self.main_window.showMaximized()
            
        # Restore window state
        state = self.settings_manager.get_setting("window/state")
        if state:
            self.main_window.restoreState(state)
            
    def save_application_settings(self):
        """Save application settings"""
        self.settings_manager.set_setting("window/geometry", self.main_window.saveGeometry())
        self.settings_manager.set_setting("window/state", self.main_window.saveState())
        
    def run(self):
        """Run the application"""
        self.main_window.show()
        return self.app.exec()
        
    def shutdown(self):
        """Clean shutdown"""
        self.save_application_settings()
        print(f"Application shutdown at {datetime.now()}")

def main():
    """Main entry point"""
    template_app = TemplateApplication()
    
    try:
        template_app.initialize()
        exit_code = template_app.run()
        template_app.shutdown()
        sys.exit(exit_code)
        
    except Exception as e:
        print(f"Application error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()