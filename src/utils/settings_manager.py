"""
Settings Manager
Handles application settings persistence
"""

from PyQt6.QtCore import QSettings
from typing import Any, Optional

class SettingsManager:
    """Manages application settings"""
    
    def __init__(self):
        self.settings = QSettings()
        
    def get_setting(self, key: str, default: Any = None) -> Any:
        """Get a setting value"""
        return self.settings.value(key, default)
        
    def set_setting(self, key: str, value: Any):
        """Set a setting value"""
        self.settings.setValue(key, value)
        
    def remove_setting(self, key: str):
        """Remove a setting"""
        self.settings.remove(key)
        
    def has_setting(self, key: str) -> bool:
        """Check if setting exists"""
        return self.settings.contains(key)
        
    def get_all_settings(self) -> dict:
        """Get all settings as dictionary"""
        result = {}
        for key in self.settings.allKeys():
            result[key] = self.settings.value(key)
        return result
        
    def clear_all_settings(self):
        """Clear all settings"""
        self.settings.clear()
        
    def sync(self):
        """Sync settings to storage"""
        self.settings.sync()