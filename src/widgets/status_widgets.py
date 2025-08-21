"""
Status Panel Widgets
Custom status display widgets
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel
from PyQt6.QtCore import QTimer, QDateTime
from datetime import datetime
try:
    import psutil
except ImportError:
    psutil = None

class StatusPanel(QWidget):
    """Status panel for status bar"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_timer()
        
    def init_ui(self):
        """Initialize UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # CPU usage
        self.cpu_label = QLabel("CPU: 0%")
        layout.addWidget(self.cpu_label)
        
        # Memory usage
        self.memory_label = QLabel("Memory: 0%")
        layout.addWidget(self.memory_label)
        
        # Current time
        self.time_label = QLabel()
        self.time_label.setText(QDateTime.currentDateTime().toString("HH:mm:ss"))
        layout.addWidget(self.time_label)
        
    def setup_timer(self):
        """Setup update timer"""
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_status)
        self.timer.start(2000)  # Update every 2 seconds
        
    def update_status(self):
        """Update status information"""
        try:
            # CPU usage
            if psutil:
                cpu_percent = psutil.cpu_percent()
                self.cpu_label.setText(f"CPU: {cpu_percent:.1f}%")
                
                # Memory usage
                memory = psutil.virtual_memory()
                self.memory_label.setText(f"Memory: {memory.percent:.1f}%")
            else:
                # Fallback if psutil not available
                self.cpu_label.setText("CPU: N/A")
                self.memory_label.setText("Memory: N/A")
                
        except Exception:
            self.cpu_label.setText("CPU: Error")
            self.memory_label.setText("Memory: Error")
            
        # Current time
        current_time = QDateTime.currentDateTime().toString("HH:mm:ss")
        self.time_label.setText(current_time)