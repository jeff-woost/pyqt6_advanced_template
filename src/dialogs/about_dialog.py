"""
About Dialog
Application about dialog
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTextEdit, QTabWidget, QWidget
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QFont
import sys

class AboutDialog(QDialog):
    """About dialog for the application"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About PyQt6 GUI Template")
        self.setModal(True)
        self.setFixedSize(500, 400)
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Header with icon and title
        header_layout = QHBoxLayout()
        
        # App icon (placeholder)
        icon_label = QLabel()
        icon_label.setText("🚀")
        icon_label.setFont(QFont("Arial", 48))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_label.setFixedSize(80, 80)
        header_layout.addWidget(icon_label)
        
        # Title and version
        title_layout = QVBoxLayout()
        
        title_label = QLabel("PyQt6 GUI Template")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_layout.addWidget(title_label)
        
        version_label = QLabel("Version 1.0.0")
        version_label.setStyleSheet("color: gray;")
        title_layout.addWidget(version_label)
        
        subtitle_label = QLabel("Comprehensive PyQt6 Widget Showcase")
        title_layout.addWidget(subtitle_label)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
        
        # Tab widget for different info
        tab_widget = QTabWidget()
        
        # About tab
        about_tab = self.create_about_tab()
        tab_widget.addTab(about_tab, "About")
        
        # System info tab
        system_tab = self.create_system_tab()
        tab_widget.addTab(system_tab, "System Info")
        
        # Credits tab
        credits_tab = self.create_credits_tab()
        tab_widget.addTab(credits_tab, "Credits")
        
        layout.addWidget(tab_widget)
        
        # Close button
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.accept)
        close_btn.setDefault(True)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
    def create_about_tab(self):
        """Create about tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        about_text = QTextEdit()
        about_text.setReadOnly(True)
        about_text.setHtml("""
        <h3>PyQt6 Comprehensive GUI Template</h3>
        
        <p>This application serves as a comprehensive template and learning resource 
        for PyQt6 GUI development. It demonstrates the usage of all major PyQt6 
        widgets, layouts, and features.</p>
        
        <h4>Features:</h4>
        <ul>
            <li>Complete widget showcase</li>
            <li>Layout management examples</li>
            <li>Custom widget creation</li>
            <li>Graphics and painting</li>
            <li>Data visualization</li>
            <li>Dialog demonstrations</li>
            <li>Theme management</li>
            <li>Settings persistence</li>
        </ul>
        
        <p><b>Author:</b> jeff-woost<br>
        <b>Date:</b> 2025-08-21<br>
        <b>License:</b> MIT License</p>
        """)
        
        layout.addWidget(about_text)
        return widget
        
    def create_system_tab(self):
        """Create system info tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        system_text = QTextEdit()
        system_text.setReadOnly(True)
        
        # Gather system information
        import platform
        from PyQt6.QtCore import QT_VERSION_STR, PYQT_VERSION_STR
        
        system_info = f"""
        <h3>System Information</h3>
        
        <table border="1" cellpadding="5">
        <tr><td><b>Operating System:</b></td><td>{platform.system()}</td></tr>
        <tr><td><b>OS Version:</b></td><td>{platform.release()}</td></tr>
        <tr><td><b>Architecture:</b></td><td>{platform.machine()}</td></tr>
        <tr><td><b>Python Version:</b></td><td>{sys.version}</td></tr>
        <tr><td><b>Qt Version:</b></td><td>{QT_VERSION_STR}</td></tr>
        <tr><td><b>PyQt6 Version:</b></td><td>{PYQT_VERSION_STR}</td></tr>
        </table>
        """
        
        system_text.setHtml(system_info)
        layout.addWidget(system_text)
        
        return widget
        
    def create_credits_tab(self):
        """Create credits tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        credits_text = QTextEdit()
        credits_text.setReadOnly(True)
        credits_text.setHtml("""
        <h3>Credits and Acknowledgments</h3>
        
        <p>This template was created to demonstrate the capabilities of PyQt6 
        and serve as a learning resource for GUI development.</p>
        
        <h4>Built with:</h4>
        <ul>
            <li><b>PyQt6</b> - Python bindings for Qt6</li>
            <li><b>Qt6</b> - Cross-platform application framework</li>
            <li><b>Python</b> - Programming language</li>
        </ul>
        
        <h4>Special Thanks:</h4>
        <ul>
            <li>The Qt Company for the Qt framework</li>
            <li>Riverbank Computing for PyQt6</li>
            <li>The Python Software Foundation</li>
            <li>The open-source community</li>
        </ul>
        
        <p>For more information about PyQt6, visit: 
        <a href="https://www.riverbankcomputing.com/software/pyqt/">
        https://www.riverbankcomputing.com/software/pyqt/</a></p>
        """)
        
        layout.addWidget(credits_text)
        return widget