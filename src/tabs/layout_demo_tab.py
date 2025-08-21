"""
Layout Demonstration Tab
Shows different layout managers
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QFormLayout, QStackedLayout, QSplitter,
    QPushButton, QLabel, QLineEdit, QTextEdit,
    QGroupBox, QFrame, QScrollArea, QTabWidget
)
from PyQt6.QtCore import Qt

class LayoutDemoTab(QWidget):
    """Tab demonstrating different layout managers"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        main_layout = QVBoxLayout(self)
        
        # Create tab widget for different layout examples
        layout_tabs = QTabWidget()
        
        # Box layouts
        layout_tabs.addTab(self.create_box_layouts(), "Box Layouts")
        
        # Grid layout
        layout_tabs.addTab(self.create_grid_layout(), "Grid Layout")
        
        # Form layout
        layout_tabs.addTab(self.create_form_layout(), "Form Layout")
        
        # Stacked layout
        layout_tabs.addTab(self.create_stacked_layout(), "Stacked Layout")
        
        # Splitter layout
        layout_tabs.addTab(self.create_splitter_layout(), "Splitters")
        
        main_layout.addWidget(layout_tabs)
        
    def create_box_layouts(self):
        """Create box layout examples"""
        widget = QWidget()
        main_layout = QHBoxLayout(widget)
        
        # Vertical box layout
        vbox_group = QGroupBox("Vertical Box Layout")
        vbox_layout = QVBoxLayout(vbox_group)
        
        for i in range(5):
            btn = QPushButton(f"Button {i+1}")
            vbox_layout.addWidget(btn)
            
        vbox_layout.addStretch()  # Add stretch at the end
        
        # Horizontal box layout
        hbox_group = QGroupBox("Horizontal Box Layout")
        hbox_layout = QHBoxLayout(hbox_group)
        
        for i in range(4):
            btn = QPushButton(f"Btn {i+1}")
            hbox_layout.addWidget(btn)
            
        hbox_layout.addStretch()  # Add stretch at the end
        
        # Nested layouts
        nested_group = QGroupBox("Nested Layouts")
        nested_main = QVBoxLayout(nested_group)
        
        # Top row
        top_layout = QHBoxLayout()
        top_layout.addWidget(QPushButton("Top Left"))
        top_layout.addWidget(QPushButton("Top Right"))
        nested_main.addLayout(top_layout)
        
        # Middle section
        middle_layout = QHBoxLayout()
        middle_layout.addWidget(QLabel("Middle:"))
        middle_layout.addWidget(QLineEdit("Enter text"))
        nested_main.addLayout(middle_layout)
        
        # Bottom section
        bottom_layout = QHBoxLayout()
        bottom_layout.addWidget(QPushButton("Cancel"))
        bottom_layout.addStretch()
        bottom_layout.addWidget(QPushButton("OK"))
        nested_main.addLayout(bottom_layout)
        
        main_layout.addWidget(vbox_group)
        main_layout.addWidget(hbox_group)
        main_layout.addWidget(nested_group)
        
        return widget
        
    def create_grid_layout(self):
        """Create grid layout example"""
        widget = QWidget()
        layout = QGridLayout(widget)
        
        # Create a calculator-like layout
        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("0", 3, 0), (".", 3, 1), ("=", 3, 2), ("+", 3, 3),
        ]
        
        # Add display at top spanning all columns
        display = QLineEdit("0")
        display.setReadOnly(True)
        display.setStyleSheet("font-size: 18px; padding: 10px;")
        layout.addWidget(display, 0, 0, 1, 4)  # row, col, rowspan, colspan
        
        # Add buttons
        for text, row, col in buttons:
            btn = QPushButton(text)
            btn.setMinimumSize(50, 50)
            layout.addWidget(btn, row + 1, col)  # +1 because display is at row 0
            
        # Set column stretch
        for col in range(4):
            layout.setColumnStretch(col, 1)
            
        return widget
        
    def create_form_layout(self):
        """Create form layout example"""
        widget = QWidget()
        layout = QFormLayout(widget)
        
        # Add form fields
        layout.addRow("Name:", QLineEdit())
        layout.addRow("Email:", QLineEdit())
        layout.addRow("Phone:", QLineEdit())
        layout.addRow("Address:", QTextEdit())
        
        # Add separator
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addRow(line)
        
        # Add more fields
        layout.addRow("Company:", QLineEdit())
        layout.addRow("Position:", QLineEdit())
        
        # Button layout
        button_layout = QHBoxLayout()
        button_layout.addWidget(QPushButton("Clear"))
        button_layout.addStretch()
        button_layout.addWidget(QPushButton("Submit"))
        
        layout.addRow(button_layout)
        
        return widget
        
    def create_stacked_layout(self):
        """Create stacked layout example"""
        widget = QWidget()
        main_layout = QVBoxLayout(widget)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        page1_btn = QPushButton("Page 1")
        page2_btn = QPushButton("Page 2")
        page3_btn = QPushButton("Page 3")
        
        button_layout.addWidget(page1_btn)
        button_layout.addWidget(page2_btn)
        button_layout.addWidget(page3_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
        # Stacked widget
        self.stacked_widget = QWidget()
        self.stacked_layout = QStackedLayout(self.stacked_widget)
        
        # Create pages
        page1 = self.create_page("Page 1", "This is the first page with some content.")
        page2 = self.create_page("Page 2", "This is the second page with different content.")
        page3 = self.create_page("Page 3", "This is the third page with more content.")
        
        self.stacked_layout.addWidget(page1)
        self.stacked_layout.addWidget(page2)
        self.stacked_layout.addWidget(page3)
        
        main_layout.addWidget(self.stacked_widget)
        
        # Connect buttons
        page1_btn.clicked.connect(lambda: self.stacked_layout.setCurrentIndex(0))
        page2_btn.clicked.connect(lambda: self.stacked_layout.setCurrentIndex(1))
        page3_btn.clicked.connect(lambda: self.stacked_layout.setCurrentIndex(2))
        
        return widget
        
    def create_page(self, title, content):
        """Create a page for stacked layout"""
        page = QWidget()
        layout = QVBoxLayout(page)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin: 20px;")
        layout.addWidget(title_label)
        
        content_label = QLabel(content)
        content_label.setWordWrap(True)
        content_label.setStyleSheet("margin: 20px;")
        layout.addWidget(content_label)
        
        layout.addStretch()
        
        return page
        
    def create_splitter_layout(self):
        """Create splitter layout example"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Horizontal splitter
        h_splitter = QSplitter(Qt.Orientation.Horizontal)
        
        left_panel = QTextEdit("Left Panel\nThis panel can be resized horizontally.")
        right_panel = QTextEdit("Right Panel\nThis panel can also be resized.")
        
        h_splitter.addWidget(left_panel)
        h_splitter.addWidget(right_panel)
        h_splitter.setSizes([200, 300])  # Set initial sizes
        
        # Vertical splitter
        v_splitter = QSplitter(Qt.Orientation.Vertical)
        
        top_panel = QTextEdit("Top Panel\nThis panel can be resized vertically.")
        bottom_panel = QTextEdit("Bottom Panel\nResize by dragging the splitter.")
        
        v_splitter.addWidget(top_panel)
        v_splitter.addWidget(bottom_panel)
        v_splitter.setSizes([150, 150])
        
        # Nested splitters
        main_splitter = QSplitter(Qt.Orientation.Horizontal)
        main_splitter.addWidget(h_splitter)
        main_splitter.addWidget(v_splitter)
        main_splitter.setSizes([400, 300])
        
        layout.addWidget(main_splitter)
        
        return widget