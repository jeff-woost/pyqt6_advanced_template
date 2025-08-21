"""
Basic Widgets Tab
Demonstrates fundamental PyQt6 widgets
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QCheckBox, QRadioButton,
    QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox,
    QDoubleSpinBox, QSlider, QProgressBar, QComboBox,
    QListWidget, QGroupBox, QButtonGroup, QFrame
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap, QFont

class BasicWidgetsTab(QWidget):
    """Tab demonstrating basic PyQt6 widgets"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_connections()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QHBoxLayout(self)
        
        # Left column - Labels and Buttons
        left_column = self.create_left_column()
        layout.addWidget(left_column)
        
        # Middle column - Input widgets
        middle_column = self.create_middle_column()
        layout.addWidget(middle_column)
        
        # Right column - Selection widgets
        right_column = self.create_right_column()
        layout.addWidget(right_column)
        
    def create_left_column(self):
        """Create left column with labels and buttons"""
        group = QGroupBox("Labels & Buttons")
        layout = QVBoxLayout(group)
        
        # Labels
        layout.addWidget(QLabel("Simple Label"))
        
        bold_label = QLabel("Bold Label")
        bold_font = QFont()
        bold_font.setBold(True)
        bold_label.setFont(bold_font)
        layout.addWidget(bold_label)
        
        colored_label = QLabel("Colored Label")
        colored_label.setStyleSheet("color: #4CAF50; font-size: 14px;")
        layout.addWidget(colored_label)
        
        # Image label
        if os.path.exists("assets/images/sample.png"):
            pixmap_label = QLabel()
            pixmap = QPixmap("assets/images/sample.png")
            pixmap_label.setPixmap(pixmap.scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatio))
            layout.addWidget(pixmap_label)
        
        # Buttons
        layout.addWidget(QLabel("Button Types:"))
        
        normal_btn = QPushButton("Normal Button")
        layout.addWidget(normal_btn)
        
        checkable_btn = QPushButton("Checkable Button")
        checkable_btn.setCheckable(True)
        layout.addWidget(checkable_btn)
        
        disabled_btn = QPushButton("Disabled Button")
        disabled_btn.setEnabled(False)
        layout.addWidget(disabled_btn)
        
        # Button with icon
        icon_btn = QPushButton("Icon Button")
        if os.path.exists("assets/icons/button_icon.png"):
            icon_btn.setIcon(QIcon("assets/icons/button_icon.png"))
        layout.addWidget(icon_btn)
        
        layout.addStretch()
        return group
        
    def create_middle_column(self):
        """Create middle column with input widgets"""
        group = QGroupBox("Input Widgets")
        layout = QVBoxLayout(group)
        
        # Line edits
        layout.addWidget(QLabel("Text Input:"))
        
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText("Enter text here...")
        layout.addWidget(self.line_edit)
        
        password_edit = QLineEdit()
        password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        password_edit.setPlaceholderText("Password...")
        layout.addWidget(password_edit)
        
        # Text areas
        layout.addWidget(QLabel("Multi-line Text:"))
        
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Rich text editor...")
        self.text_edit.setMaximumHeight(80)
        layout.addWidget(self.text_edit)
        
        self.plain_text_edit = QPlainTextEdit()
        self.plain_text_edit.setPlaceholderText("Plain text editor...")
        self.plain_text_edit.setMaximumHeight(60)
        layout.addWidget(self.plain_text_edit)
        
        # Numeric inputs
        layout.addWidget(QLabel("Numeric Input:"))
        
        self.spin_box = QSpinBox()
        self.spin_box.setRange(0, 100)
        self.spin_box.setValue(50)
        layout.addWidget(self.spin_box)
        
        self.double_spin_box = QDoubleSpinBox()
        self.double_spin_box.setRange(0.0, 100.0)
        self.double_spin_box.setValue(25.5)
        self.double_spin_box.setDecimals(2)
        layout.addWidget(self.double_spin_box)
        
        # Slider and progress
        layout.addWidget(QLabel("Slider & Progress:"))
        
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(30)
        layout.addWidget(self.slider)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(30)
        layout.addWidget(self.progress_bar)
        
        layout.addStretch()
        return group
        
    def create_right_column(self):
        """Create right column with selection widgets"""
        group = QGroupBox("Selection Widgets")
        layout = QVBoxLayout(group)
        
        # Checkboxes
        layout.addWidget(QLabel("Checkboxes:"))
        
        self.checkbox1 = QCheckBox("Option 1")
        self.checkbox2 = QCheckBox("Option 2")
        self.checkbox3 = QCheckBox("Option 3 (Checked)")
        self.checkbox3.setChecked(True)
        
        layout.addWidget(self.checkbox1)
        layout.addWidget(self.checkbox2)
        layout.addWidget(self.checkbox3)
        
        # Radio buttons
        layout.addWidget(QLabel("Radio Buttons:"))
        
        self.radio_group = QButtonGroup()
        
        self.radio1 = QRadioButton("Choice A")
        self.radio2 = QRadioButton("Choice B (Selected)")
        self.radio3 = QRadioButton("Choice C")
        
        self.radio_group.addButton(self.radio1)
        self.radio_group.addButton(self.radio2)
        self.radio_group.addButton(self.radio3)
        
        self.radio2.setChecked(True)
        
        layout.addWidget(self.radio1)
        layout.addWidget(self.radio2)
        layout.addWidget(self.radio3)
        
        # Combo box
        layout.addWidget(QLabel("Combo Box:"))
        
        self.combo_box = QComboBox()
        self.combo_box.addItems([
            "Select an option...",
            "Option 1",
            "Option 2", 
            "Option 3",
            "Option 4"
        ])
        layout.addWidget(self.combo_box)
        
        # List widget
        layout.addWidget(QLabel("List Widget:"))
        
        self.list_widget = QListWidget()
        self.list_widget.addItems([
            "List Item 1",
            "List Item 2",
            "List Item 3",
            "List Item 4",
            "List Item 5"
        ])
        self.list_widget.setMaximumHeight(120)
        layout.addWidget(self.list_widget)
        
        layout.addStretch()
        return group
        
    def setup_connections(self):
        """Setup widget connections"""
        # Connect slider to progress bar
        self.slider.valueChanged.connect(self.progress_bar.setValue)
        
        # Connect spin box to slider
        self.spin_box.valueChanged.connect(self.slider.setValue)
        self.slider.valueChanged.connect(self.spin_box.setValue)
        
        # Connect text changes
        self.line_edit.textChanged.connect(self.on_text_changed)
        
        # Connect selection changes
        self.combo_box.currentTextChanged.connect(self.on_combo_changed)
        self.list_widget.currentTextChanged.connect(self.on_list_changed)
        
    def on_text_changed(self, text):
        """Handle text change"""
        print(f"Line edit text changed: {text}")
        
    def on_combo_changed(self, text):
        """Handle combo box selection"""
        print(f"Combo box selection: {text}")
        
    def on_list_changed(self, text):
        """Handle list selection"""
        print(f"List selection: {text}")