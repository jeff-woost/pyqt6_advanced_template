"""
Dock Widgets
Dockable panel widgets for the main window
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTreeWidget,
    QTreeWidgetItem, QListWidget, QListWidgetItem,
    QTextEdit, QPushButton, QLabel, QGroupBox,
    QSlider, QSpinBox, QComboBox, QCheckBox
)
from PyQt6.QtCore import Qt, QDateTime
from datetime import datetime

class PropertyDock(QWidget):
    """Property panel dock widget"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout(self)
        
        # Properties tree
        properties_group = QGroupBox("Properties")
        properties_layout = QVBoxLayout(properties_group)
        
        self.properties_tree = QTreeWidget()
        self.properties_tree.setHeaderLabels(["Property", "Value"])
        
        # Add sample properties
        self.add_sample_properties()
        
        properties_layout.addWidget(self.properties_tree)
        layout.addWidget(properties_group)
        
        # Quick actions
        actions_group = QGroupBox("Quick Actions")
        actions_layout = QVBoxLayout(actions_group)
        
        actions_layout.addWidget(QPushButton("Reset Properties"))
        actions_layout.addWidget(QPushButton("Save Settings"))
        actions_layout.addWidget(QPushButton("Load Template"))
        
        layout.addWidget(actions_group)
        return
        
    def add_sample_properties(self):
        """Add sample properties to tree"""
        # Appearance properties
        appearance_item = QTreeWidgetItem(["Appearance", ""])
        appearance_item.addChild(QTreeWidgetItem(["Theme", "Dark"]))
        appearance_item.addChild(QTreeWidgetItem(["Font Size", "12"]))
        appearance_item.addChild(QTreeWidgetItem(["Font Family", "Arial"]))
        self.properties_tree.addTopLevelItem(appearance_item)
        
        # Behavior properties
        behavior_item = QTreeWidgetItem(["Behavior", ""])
        behavior_item.addChild(QTreeWidgetItem(["Auto Save", "True"]))
        behavior_item.addChild(QTreeWidgetItem(["Confirm Exit", "True"]))
        behavior_item.addChild(QTreeWidgetItem(["Show Tooltips", "True"]))
        self.properties_tree.addTopLevelItem(behavior_item)
        
        # Data properties
        data_item = QTreeWidgetItem(["Data", ""])
        data_item.addChild(QTreeWidgetItem(["Source", "Local File"]))
        data_item.addChild(QTreeWidgetItem(["Auto Refresh", "False"]))
        data_item.addChild(QTreeWidgetItem(["Cache Size", "10 MB"]))
        self.properties_tree.addTopLevelItem(data_item)
        
        # Export properties
        export_item = QTreeWidgetItem(["Export", ""])
        export_item.addChild(QTreeWidgetItem(["Format", "Excel"]))
        export_item.addChild(QTreeWidgetItem(["Include Headers", "True"]))
        export_item.addChild(QTreeWidgetItem(["Auto Export", "False"]))
        self.properties_tree.addTopLevelItem(export_item)
        
        self.properties_tree.expandAll()
        return

class LogDock(QWidget):
    """Log panel dock widget"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout(self)
        
        # Log controls
        controls_layout = QHBoxLayout()
        
        controls_layout.addWidget(QLabel("Level:"))
        
        level_combo = QComboBox()
        level_combo.addItems(["All", "Info", "Warning", "Error"])
        controls_layout.addWidget(level_combo)
        
        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self.clear_log)
        controls_layout.addWidget(clear_btn)
        
        save_btn = QPushButton("Save Log")
        save_btn.clicked.connect(self.save_log)
        controls_layout.addWidget(save_btn)
        
        controls_layout.addStretch()
        
        layout.addLayout(controls_layout)
        
        # Log display
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setMaximumBlockCount(1000)  # Limit log size
        
        # Add sample log entries
        self.add_sample_logs()
        
        layout.addWidget(self.log_text)
        return
        
    def add_sample_logs(self):
        """Add sample log entries"""
        current_time = QDateTime.currentDateTime()
        logs = [
            f"[{current_time.toString('HH:mm:ss')}] INFO: Application started",
            f"[{current_time.addSecs(-5).toString('HH:mm:ss')}] INFO: Loading configuration from config.yaml",
            f"[{current_time.addSecs(-4).toString('HH:mm:ss')}] INFO: Configuration loaded successfully",
            f"[{current_time.addSecs(-3).toString('HH:mm:ss')}] INFO: Initializing UI components",
            f"[{current_time.addSecs(-2).toString('HH:mm:ss')}] WARNING: No custom theme found, using default",
            f"[{current_time.addSecs(-1).toString('HH:mm:ss')}] INFO: Ready"
        ]
        
        for log in logs:
            if "WARNING" in log:
                self.log_text.append(f"<span style='color: orange;'>{log}</span>")
            elif "ERROR" in log:
                self.log_text.append(f"<span style='color: red;'>{log}</span>")
            else:
                self.log_text.append(log)
        return
            
    def clear_log(self):
        """Clear log contents"""
        self.log_text.clear()
        current_time = QDateTime.currentDateTime().toString('HH:mm:ss')
        self.log_text.append(f"[{current_time}] INFO: Log cleared")
        return
        
    def save_log(self):
        """Save log contents to file"""
        from PyQt6.QtWidgets import QFileDialog
        filename, _ = QFileDialog.getSaveFileName(self, "Save Log", "", "Text Files (*.txt);;All Files (*)")
        
        if filename:
            try:
                with open(filename, 'w') as f:
                    f.write(self.log_text.toPlainText())
                
                current_time = QDateTime.currentDateTime().toString('HH:mm:ss')
                self.log_text.append(f"<span style='color: green;'>[{current_time}] INFO: Log saved to {filename}</span>")
            except Exception as e:
                current_time = QDateTime.currentDateTime().toString('HH:mm:ss')
                self.log_text.append(f"<span style='color: red;'>[{current_time}] ERROR: Failed to save log: {str(e)}</span>")
        return

class ToolboxDock(QWidget):
    """Toolbox panel dock widget"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout(self)
        
        # Drawing tools
        drawing_group = QGroupBox("Drawing Tools")
        drawing_layout = QVBoxLayout(drawing_group)
        
        tools = ["Select", "Pen", "Brush", "Rectangle", "Circle", "Line", "Text"]
        self.tool_buttons = []
        
        for tool in tools:
            btn = QPushButton(tool)
            btn.setCheckable(True)
            btn.clicked.connect(lambda checked, t=tool: self.select_tool(t))
            if tool == "Select":
                btn.setChecked(True)
            drawing_layout.addWidget(btn)
            self.tool_buttons.append(btn)
            
        drawing_layout.addStretch()
        layout.addWidget(drawing_group)
        
        # Properties
        props_group = QGroupBox("Tool Properties")
        props_layout = QVBoxLayout(props_group)
        
        # Line width
        props_layout.addWidget(QLabel("Line Width:"))
        width_slider = QSlider(Qt.Orientation.Horizontal)
        width_slider.setRange(1, 10)
        width_slider.setValue(2)
        props_layout.addWidget(width_slider)
        
        # Color
        props_layout.addWidget(QLabel("Color:"))
        color_combo = QComboBox()
        color_combo.addItems(["Black", "Red", "Green", "Blue", "Yellow", "Custom..."])
        props_layout.addWidget(color_combo)
        
        # Fill
        fill_check = QCheckBox("Fill Shape")
        props_layout.addWidget(fill_check)
        
        # Size
        props_layout.addWidget(QLabel("Size:"))
        size_spin = QSpinBox()
        size_spin.setRange(1, 100)
        size_spin.setValue(10)
        props_layout.addWidget(size_spin)
        
        layout.addWidget(props_group)
        
        layout.addStretch()
        return
        
    def select_tool(self, tool_name):
        """Handle tool selection"""
        # Uncheck all other tools
        for btn in self.tool_buttons:
            if btn.text() != tool_name:
                btn.setChecked(False)
        
        # Display the selected tool
        current_time = QDateTime.currentDateTime().toString('HH:mm:ss')
        print(f"[{current_time}] Selected tool: {tool_name}")
        return