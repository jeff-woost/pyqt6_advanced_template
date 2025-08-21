"""
Input Widgets Tab
Comprehensive demonstration of input widgets
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox,
    QDoubleSpinBox, QSlider, QDial, QScrollBar,
    QComboBox, QFontComboBox, QDateEdit, QTimeEdit,
    QDateTimeEdit, QCalendarWidget, QKeySequenceEdit,
    QGroupBox, QLabel, QPushButton, QCheckBox,
    QButtonGroup, QRadioButton, QListWidget,
    QListWidgetItem, QTableWidget, QTableWidgetItem,
    QTreeWidget, QTreeWidgetItem, QTabWidget
)
from PyQt6.QtCore import Qt, QDate, QTime, QDateTime
from PyQt6.QtGui import QFont, QKeySequence

class InputWidgetsTab(QWidget):
    """Tab demonstrating input widgets"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_connections()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Create tab widget for different input categories
        input_tabs = QTabWidget()
        
        # Text input tab
        input_tabs.addTab(self.create_text_inputs(), "Text Input")
        
        # Numeric input tab
        input_tabs.addTab(self.create_numeric_inputs(), "Numeric Input")
        
        # Date/Time input tab
        input_tabs.addTab(self.create_datetime_inputs(), "Date/Time")
        
        # Selection input tab
        input_tabs.addTab(self.create_selection_inputs(), "Selection")
        
        layout.addWidget(input_tabs)
        
    def create_text_inputs(self):
        """Create text input widgets"""
        widget = QWidget()
        layout = QGridLayout(widget)
        
        row = 0
        
        # Basic line edit
        layout.addWidget(QLabel("Basic Line Edit:"), row, 0)
        self.basic_line_edit = QLineEdit()
        self.basic_line_edit.setPlaceholderText("Enter text...")
        layout.addWidget(self.basic_line_edit, row, 1)
        row += 1
        
        # Password line edit
        layout.addWidget(QLabel("Password:"), row, 0)
        self.password_edit = QLineEdit()
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.setPlaceholderText("Password...")
        layout.addWidget(self.password_edit, row, 1)
        row += 1
        
        # Read-only line edit
        layout.addWidget(QLabel("Read-only:"), row, 0)
        readonly_edit = QLineEdit("This is read-only")
        readonly_edit.setReadOnly(True)
        layout.addWidget(readonly_edit, row, 1)
        row += 1
        
        # Text edit (rich text)
        layout.addWidget(QLabel("Rich Text Edit:"), row, 0)
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Rich text editor with formatting...")
        self.text_edit.setMaximumHeight(100)
        layout.addWidget(self.text_edit, row, 1)
        row += 1
        
        # Plain text edit
        layout.addWidget(QLabel("Plain Text Edit:"), row, 0)
        self.plain_text_edit = QPlainTextEdit()
        self.plain_text_edit.setPlaceholderText("Plain text editor...")
        self.plain_text_edit.setMaximumHeight(100)
        layout.addWidget(self.plain_text_edit, row, 1)
        row += 1
        
        # Key sequence edit
        layout.addWidget(QLabel("Key Sequence:"), row, 0)
        self.key_sequence_edit = QKeySequenceEdit()
        self.key_sequence_edit.setKeySequence(QKeySequence("Ctrl+S"))
        layout.addWidget(self.key_sequence_edit, row, 1)
        
        return widget
        
    def create_numeric_inputs(self):
        """Create numeric input widgets"""
        widget = QWidget()
        layout = QGridLayout(widget)
        
        row = 0
        
        # Spin box
        layout.addWidget(QLabel("Spin Box:"), row, 0)
        self.spin_box = QSpinBox()
        self.spin_box.setRange(-100, 100)
        self.spin_box.setValue(0)
        self.spin_box.setSuffix(" units")
        layout.addWidget(self.spin_box, row, 1)
        row += 1
        
        # Double spin box
        layout.addWidget(QLabel("Double Spin Box:"), row, 0)
        self.double_spin_box = QDoubleSpinBox()
        self.double_spin_box.setRange(0.0, 1000.0)
        self.double_spin_box.setValue(123.45)
        self.double_spin_box.setDecimals(3)
        self.double_spin_box.setPrefix("$")
        layout.addWidget(self.double_spin_box, row, 1)
        row += 1
        
        # Horizontal slider
        layout.addWidget(QLabel("Horizontal Slider:"), row, 0)
        self.h_slider = QSlider(Qt.Orientation.Horizontal)
        self.h_slider.setRange(0, 100)
        self.h_slider.setValue(50)
        self.h_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.h_slider.setTickInterval(10)
        layout.addWidget(self.h_slider, row, 1)
        row += 1
        
        # Vertical slider
        layout.addWidget(QLabel("Vertical Slider:"), row, 0)
        v_slider_widget = QWidget()
        v_slider_layout = QHBoxLayout(v_slider_widget)
        v_slider_layout.setContentsMargins(0, 0, 0, 0)
        
        self.v_slider = QSlider(Qt.Orientation.Vertical)
        self.v_slider.setRange(0, 100)
        self.v_slider.setValue(30)
        self.v_slider.setTickPosition(QSlider.TickPosition.TicksLeft)
        self.v_slider.setMaximumHeight(100)
        v_slider_layout.addWidget(self.v_slider)
        v_slider_layout.addStretch()
        
        layout.addWidget(v_slider_widget, row, 1)
        row += 1
        
        # Dial
        layout.addWidget(QLabel("Dial:"), row, 0)
        self.dial = QDial()
        self.dial.setRange(0, 360)
        self.dial.setValue(45)
        self.dial.setNotchesVisible(True)
        self.dial.setMaximumSize(100, 100)
        layout.addWidget(self.dial, row, 1)
        row += 1
        
        # Scroll bar
        layout.addWidget(QLabel("Scroll Bar:"), row, 0)
        self.scroll_bar = QScrollBar(Qt.Orientation.Horizontal)
        self.scroll_bar.setRange(0, 100)
        self.scroll_bar.setValue(25)
        layout.addWidget(self.scroll_bar, row, 1)
        
        return widget
        
    def create_datetime_inputs(self):
        """Create date/time input widgets"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Date edit
        date_group = QGroupBox("Date Input")
        date_layout = QGridLayout(date_group)
        
        date_layout.addWidget(QLabel("Date Edit:"), 0, 0)
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        date_layout.addWidget(self.date_edit, 0, 1)
        
        # Time edit
        date_layout.addWidget(QLabel("Time Edit:"), 1, 0)
        self.time_edit = QTimeEdit()
        self.time_edit.setTime(QTime.currentTime())
        date_layout.addWidget(self.time_edit, 1, 1)
        
        # DateTime edit
        date_layout.addWidget(QLabel("DateTime Edit:"), 2, 0)
        self.datetime_edit = QDateTimeEdit()
        self.datetime_edit.setDateTime(QDateTime.currentDateTime())
        date_layout.addWidget(self.datetime_edit, 2, 1)
        
        layout.addWidget(date_group)
        
        # Calendar widget
        calendar_group = QGroupBox("Calendar Widget")
        calendar_layout = QVBoxLayout(calendar_group)
        
        self.calendar = QCalendarWidget()
        self.calendar.setMaximumHeight(200)
        calendar_layout.addWidget(self.calendar)
        
        layout.addWidget(calendar_group)
        
        return widget
        
    def create_selection_inputs(self):
        """Create selection input widgets"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        
        # Left column - Combo boxes
        left_group = QGroupBox("Combo Boxes")
        left_layout = QVBoxLayout(left_group)
        
        left_layout.addWidget(QLabel("Standard Combo:"))
        self.combo_box = QComboBox()
        self.combo_box.addItems([
            "Option 1", "Option 2", "Option 3", "Option 4"
        ])
        self.combo_box.setEditable(True)
        left_layout.addWidget(self.combo_box)
        
        left_layout.addWidget(QLabel("Font Combo:"))
        self.font_combo = QFontComboBox()
        left_layout.addWidget(self.font_combo)
        
        left_layout.addStretch()
        layout.addWidget(left_group)
        
        # Right column - Lists and tables
        right_group = QGroupBox("Lists")
        right_layout = QVBoxLayout(right_group)
        
        right_layout.addWidget(QLabel("List Widget:"))
        self.list_widget = QListWidget()
        for i in range(10):
            item = QListWidgetItem(f"List Item {i+1}")
            if i % 3 == 0:
                item.setCheckState(Qt.CheckState.Checked)
            self.list_widget.addItem(item)
        self.list_widget.setMaximumHeight(150)
        right_layout.addWidget(self.list_widget)
        
        layout.addWidget(right_group)
        
        return widget
        
    def setup_connections(self):
        """Setup widget connections"""
        # Connect numeric widgets
        self.spin_box.valueChanged.connect(self.h_slider.setValue)
        self.h_slider.valueChanged.connect(self.spin_box.setValue)
        
        # Connect sliders
        self.v_slider.valueChanged.connect(self.dial.setValue)
        self.dial.valueChanged.connect(self.v_slider.setValue)
        
        # Connect text changes
        self.basic_line_edit.textChanged.connect(self.on_text_changed)
        
        # Connect date/time changes
        self.calendar.selectionChanged.connect(self.on_date_selected)
        
    def on_text_changed(self, text):
        """Handle text change"""
        print(f"Text changed: {text}")
        
    def on_date_selected(self):
        """Handle date selection"""
        selected_date = self.calendar.selectedDate()
        print(f"Date selected: {selected_date.toString()}")