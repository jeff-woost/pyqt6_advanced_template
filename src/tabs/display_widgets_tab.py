"""
Display Widgets Tab
Demonstrates widgets for displaying information
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QTextBrowser, QLCDNumber, QProgressBar,
    QTableWidget, QTableWidgetItem, QTreeWidget,
    QTreeWidgetItem, QListWidget, QListWidgetItem,
    QGroupBox, QPushButton, QHeaderView, QTabWidget,
    QFrame, QApplication
)
from PyQt6.QtCore import Qt, QTimer, QDateTime
from PyQt6.QtGui import QPixmap, QFont, QColor
import os

class DisplayWidgetsTab(QWidget):
    """Tab demonstrating display widgets"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_timers()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Create tab widget for different display categories
        display_tabs = QTabWidget()
        
        # Labels and text
        display_tabs.addTab(self.create_text_displays(), "Text Display")
        
        # Tables and lists
        display_tabs.addTab(self.create_data_displays(), "Data Display")
        
        # Progress and indicators
        display_tabs.addTab(self.create_indicators(), "Indicators")
        
        layout.addWidget(display_tabs)
        
    def create_text_displays(self):
        """Create text display widgets"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        
        # Left column - Labels
        left_group = QGroupBox("Labels")
        left_layout = QVBoxLayout(left_group)
        
        # Simple label
        simple_label = QLabel("Simple Text Label")
        left_layout.addWidget(simple_label)
        
        # Styled label
        styled_label = QLabel("Styled Label")
        styled_label.setStyleSheet("""
            QLabel {
                background-color: #4CAF50;
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
        """)
        left_layout.addWidget(styled_label)
        
        # Multi-line label
        multiline_label = QLabel("Multi-line Label\nSecond Line\nThird Line")
        multiline_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        multiline_label.setFrameStyle(QFrame.Shape.Box)
        left_layout.addWidget(multiline_label)
        
        # Image label (if image exists)
        if os.path.exists("assets/images/sample.png"):
            image_label = QLabel()
            pixmap = QPixmap("assets/images/sample.png")
            image_label.setPixmap(pixmap.scaled(100, 100, Qt.AspectRatioMode.KeepAspectRatio))
            image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            left_layout.addWidget(image_label)
        else:
            placeholder_label = QLabel("Image Placeholder\n(No image found)")
            placeholder_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            placeholder_label.setStyleSheet("border: 2px dashed #ccc; padding: 20px;")
            left_layout.addWidget(placeholder_label)
        
        # Rich text label
        rich_label = QLabel('<b>Bold</b>, <i>Italic</i>, <u>Underlined</u>')
        rich_label.setTextFormat(Qt.TextFormat.RichText)
        left_layout.addWidget(rich_label)
        
        # URL label
        url_label = QLabel('<a href="https://www.qt.io">Visit Qt Website</a>')
        url_label.setTextFormat(Qt.TextFormat.RichText)
        url_label.setOpenExternalLinks(True)
        left_layout.addWidget(url_label)
        
        left_layout.addStretch()
        layout.addWidget(left_group)
        
        # Right column - Text browser
        right_group = QGroupBox("Text Browser")
        right_layout = QVBoxLayout(right_group)
        
        self.text_browser = QTextBrowser()
        self.text_browser.setHtml("""
        <h2>Text Browser Widget</h2>
        <p>This widget can display <b>rich HTML content</b> including:</p>
        <ul>
            <li><i>Italic text</i></li>
            <li><b>Bold text</b></li>
            <li><u>Underlined text</u></li>
            <li><font color="red">Colored text</font></li>
        </ul>
        
        <h3>Links and Navigation</h3>
        <p>You can include <a href="https://www.qt.io">clickable links</a>.</p>
        
        <h3>Code Example</h3>
        <pre style="background-color: #f0f0f0; padding: 10px;">
def hello_world():
    print("Hello, PyQt6!")
        </pre>
        
        <table border="1" cellpadding="5">
        <tr><th>Feature</th><th>Supported</th></tr>
        <tr><td>HTML</td><td>✓</td></tr>
        <tr><td>CSS</td><td>✓</td></tr>
        <tr><td>Images</td><td>✓</td></tr>
        <tr><td>Tables</td><td>✓</td></tr>
        </table>
        
        <p><small>This content is scrollable if it exceeds the widget size.</small></p>
        """)
        right_layout.addWidget(self.text_browser)
        
        # Text browser controls
        controls_layout = QHBoxLayout()
        
        back_btn = QPushButton("Back")
        back_btn.clicked.connect(self.text_browser.backward)
        controls_layout.addWidget(back_btn)
        
        forward_btn = QPushButton("Forward")
        forward_btn.clicked.connect(self.text_browser.forward)
        controls_layout.addWidget(forward_btn)
        
        home_btn = QPushButton("Home")
        home_btn.clicked.connect(self.text_browser.home)
        controls_layout.addWidget(home_btn)
        
        controls_layout.addStretch()
        
        reload_btn = QPushButton("Reload Content")
        reload_btn.clicked.connect(self.reload_text_content)
        controls_layout.addWidget(reload_btn)
        
        right_layout.addLayout(controls_layout)
        
        layout.addWidget(right_group)
        
        return widget
        
    def create_data_displays(self):
        """Create data display widgets"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Top section - Table widget
        table_group = QGroupBox("Table Widget")
        table_layout = QVBoxLayout(table_group)
        
        self.table_widget = QTableWidget(5, 4)
        self.table_widget.setHorizontalHeaderLabels(['Name', 'Age', 'City', 'Country'])
        
        # Populate table with sample data
        sample_data = [
            ['John Doe', '25', 'New York', 'USA'],
            ['Jane Smith', '30', 'London', 'UK'],
            ['Bob Johnson', '35', 'Toronto', 'Canada'],
            ['Alice Brown', '28', 'Sydney', 'Australia'],
            ['Charlie Wilson', '42', 'Berlin', 'Germany']
        ]
        
        for row, row_data in enumerate(sample_data):
            for col, value in enumerate(row_data):
                self.table_widget.setItem(row, col, QTableWidgetItem(value))
        
        # Configure table
        self.table_widget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table_widget.setAlternatingRowColors(True)
        self.table_widget.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table_widget.setSortingEnabled(True)
        
        # Table controls
        table_controls = QHBoxLayout()
        
        add_row_btn = QPushButton("Add Row")
        add_row_btn.clicked.connect(self.add_table_row)
        table_controls.addWidget(add_row_btn)
        
        remove_row_btn = QPushButton("Remove Selected")
        remove_row_btn.clicked.connect(self.remove_table_row)
        table_controls.addWidget(remove_row_btn)
        
        clear_table_btn = QPushButton("Clear Table")
        clear_table_btn.clicked.connect(self.clear_table)
        table_controls.addWidget(clear_table_btn)
        
        table_controls.addStretch()
        
        table_layout.addWidget(self.table_widget)
        table_layout.addLayout(table_controls)
        layout.addWidget(table_group)
        
        # Bottom section - Tree and List
        bottom_layout = QHBoxLayout()
        
        # Tree widget
        tree_group = QGroupBox("Tree Widget")
        tree_layout = QVBoxLayout(tree_group)
        
        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderLabels(['Item', 'Type', 'Size'])
        
        # Create tree structure
        root_items = []
        
        # Documents folder
        docs_item = QTreeWidgetItem(['Documents', 'Folder', '--'])
        docs_item.addChild(QTreeWidgetItem(['report.pdf', 'PDF', '1.2 MB']))
        docs_item.addChild(QTreeWidgetItem(['presentation.pptx', 'PowerPoint', '5.8 MB']))
        docs_item.addChild(QTreeWidgetItem(['notes.txt', 'Text', '15 KB']))
        root_items.append(docs_item)
        
        # Images folder
        images_item = QTreeWidgetItem(['Images', 'Folder', '--'])
        images_item.addChild(QTreeWidgetItem(['photo1.jpg', 'JPEG', '2.3 MB']))
        images_item.addChild(QTreeWidgetItem(['photo2.png', 'PNG', '1.8 MB']))
        images_item.addChild(QTreeWidgetItem(['screenshot.bmp', 'BMP', '4.1 MB']))
        root_items.append(images_item)
        
        # Projects folder
        projects_item = QTreeWidgetItem(['Projects', 'Folder', '--'])
        pyqt_item = QTreeWidgetItem(['PyQt6_Project', 'Folder', '--'])
        pyqt_item.addChild(QTreeWidgetItem(['main.py', 'Python', '15 KB']))
        pyqt_item.addChild(QTreeWidgetItem(['requirements.txt', 'Text', '2 KB']))
        pyqt_item.addChild(QTreeWidgetItem(['README.md', 'Markdown', '8 KB']))
        projects_item.addChild(pyqt_item)
        
        web_item = QTreeWidgetItem(['Web_Project', 'Folder', '--'])
        web_item.addChild(QTreeWidgetItem(['index.html', 'HTML', '12 KB']))
        web_item.addChild(QTreeWidgetItem(['style.css', 'CSS', '8 KB']))
        web_item.addChild(QTreeWidgetItem(['script.js', 'JavaScript', '25 KB']))
        projects_item.addChild(web_item)
        
        root_items.append(projects_item)
        
        self.tree_widget.addTopLevelItems(root_items)
        self.tree_widget.expandAll()
        
        # Tree controls
        tree_controls = QHBoxLayout()
        
        expand_btn = QPushButton("Expand All")
        expand_btn.clicked.connect(self.tree_widget.expandAll)
        tree_controls.addWidget(expand_btn)
        
        collapse_btn = QPushButton("Collapse All")
        collapse_btn.clicked.connect(self.tree_widget.collapseAll)
        tree_controls.addWidget(collapse_btn)
        
        tree_layout.addWidget(self.tree_widget)
        tree_layout.addLayout(tree_controls)
        bottom_layout.addWidget(tree_group)
        
        # List widget
        list_group = QGroupBox("List Widget")
        list_layout = QVBoxLayout(list_group)
        
        self.list_widget = QListWidget()
        
        # Add items with different properties
        items_data = [
            ("Important Task", True, False),
            ("Regular Item", False, False),
            ("Completed Task", True, True),
            ("Disabled Item", False, False),
            ("Priority Item", True, False),
            ("Another Task", False, False),
            ("Finished Work", True, True),
            ("Regular Entry", False, False)
        ]
        
        for i, (text, checkable, checked) in enumerate(items_data):
            item = QListWidgetItem(text)
            if checkable:
                item.setCheckState(Qt.CheckState.Checked if checked else Qt.CheckState.Unchecked)
            if i == 3:  # Disable one item
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEnabled)
            self.list_widget.addItem(item)
        
        # List controls
        list_controls = QHBoxLayout()
        
        add_btn = QPushButton("Add Item")
        add_btn.clicked.connect(self.add_list_item)
        list_controls.addWidget(add_btn)
        
        remove_btn = QPushButton("Remove Selected")
        remove_btn.clicked.connect(self.remove_list_item)
        list_controls.addWidget(remove_btn)
        
        check_all_btn = QPushButton("Check All")
        check_all_btn.clicked.connect(self.check_all_items)
        list_controls.addWidget(check_all_btn)
        
        clear_btn = QPushButton("Clear All")
        clear_btn.clicked.connect(self.list_widget.clear)
        list_controls.addWidget(clear_btn)
        
        list_layout.addWidget(self.list_widget)
        list_layout.addLayout(list_controls)
        list_group.setMaximumWidth(250)
        bottom_layout.addWidget(list_group)
        
        layout.addLayout(bottom_layout)
        
        return widget
        
    def create_indicators(self):
        """Create progress and indicator widgets"""
        widget = QWidget()
        layout = QGridLayout(widget)
        
        # Progress bars
        layout.addWidget(QLabel("Progress Bars:"), 0, 0)
        
        self.progress_bar1 = QProgressBar()
        self.progress_bar1.setRange(0, 100)
        self.progress_bar1.setValue(25)
        layout.addWidget(self.progress_bar1, 0, 1)
        
        self.progress_bar2 = QProgressBar()
        self.progress_bar2.setRange(0, 100)
        self.progress_bar2.setValue(75)
        self.progress_bar2.setTextVisible(True)
        self.progress_bar2.setFormat("Custom: %p%")
        layout.addWidget(self.progress_bar2, 1, 1)
        
        # Indeterminate progress bar
        self.progress_bar3 = QProgressBar()
        self.progress_bar3.setRange(0, 0)  # Indeterminate
        layout.addWidget(self.progress_bar3, 2, 1)
        
        # Vertical progress bar
        self.progress_bar4 = QProgressBar()
        self.progress_bar4.setOrientation(Qt.Orientation.Vertical)
        self.progress_bar4.setRange(0, 100)
        self.progress_bar4.setValue(60)
        layout.addWidget(self.progress_bar4, 0, 2, 3, 1)
        
        # LCD Numbers
        layout.addWidget(QLabel("LCD Numbers:"), 3, 0)
        
        self.lcd_number = QLCDNumber(8)
        self.lcd_number.display(12345.67)
        self.lcd_number.setSegmentStyle(QLCDNumber.SegmentStyle.Filled)
        layout.addWidget(self.lcd_number, 3, 1)
        
        # Hex LCD
        layout.addWidget(QLabel("Hex Display:"), 4, 0)
        self.hex_lcd = QLCDNumber(4)
        self.hex_lcd.setMode(QLCDNumber.Mode.Hex)
        self.hex_lcd.display(255)
        layout.addWidget(self.hex_lcd, 4, 1)
        
        # Binary LCD
        layout.addWidget(QLabel("Binary Display:"), 5, 0)
        self.bin_lcd = QLCDNumber(8)
        self.bin_lcd.setMode(QLCDNumber.Mode.Bin)
        self.bin_lcd.display(42)
        layout.addWidget(self.bin_lcd, 5, 1)
        
        # Octal LCD
        layout.addWidget(QLabel("Octal Display:"), 6, 0)
        self.oct_lcd = QLCDNumber(6)
        self.oct_lcd.setMode(QLCDNumber.Mode.Oct)
        self.oct_lcd.display(64)
        layout.addWidget(self.oct_lcd, 6, 1)
        
        return widget
        
    def setup_timers(self):
        """Setup timers for animated displays"""
        # Timer for progress bars
        self.progress_timer = QTimer()
        self.progress_timer.timeout.connect(self.update_progress)
        self.progress_timer.start(100)  # Update every 100ms
        
        # Timer for LCD display
        self.lcd_timer = QTimer()
        self.lcd_timer.timeout.connect(self.update_lcd)
        self.lcd_timer.start(1000)  # Update every second
        
        self.progress_direction = 1
        self.lcd_counter = 0
        
    def update_progress(self):
        """Update progress bar animations"""
        current_value = self.progress_bar1.value()
        
        if current_value >= 100:
            self.progress_direction = -1
        elif current_value <= 0:
            self.progress_direction = 1
            
        new_value = current_value + self.progress_direction
        self.progress_bar1.setValue(new_value)
        self.progress_bar4.setValue(new_value)
        
    def update_lcd(self):
        """Update LCD display"""
        self.lcd_counter += 1
        self.lcd_number.display(self.lcd_counter)
        
        # Update other displays
        self.hex_lcd.display((self.lcd_counter * 16) % 65536)
        self.bin_lcd.display(self.lcd_counter % 256)
        self.oct_lcd.display((self.lcd_counter * 8) % 512)
        
        if self.lcd_counter >= 9999999:
            self.lcd_counter = 0
            
    def reload_text_content(self):
        """Reload text browser content"""
        import random
        colors = ['red', 'blue', 'green', 'orange', 'purple']
        color = random.choice(colors)
        
        new_content = f"""
        <h2>Updated Content</h2>
        <p>Content reloaded at {QDateTime.currentDateTime().toString('HH:mm:ss')}</p>
        <p style="color: {color};">This text is {color}!</p>
        <p>Random number: {random.randint(1, 1000)}</p>
        """
        
        self.text_browser.setHtml(new_content)
        
    def add_table_row(self):
        """Add a new row to the table"""
        row_count = self.table_widget.rowCount()
        self.table_widget.insertRow(row_count)
        
        # Add sample data to new row
        sample_names = ["New Person", "Test User", "Example Name"]
        import random
        name = random.choice(sample_names)
        age = str(random.randint(20, 60))
        
        self.table_widget.setItem(row_count, 0, QTableWidgetItem(name))
        self.table_widget.setItem(row_count, 1, QTableWidgetItem(age))
        self.table_widget.setItem(row_count, 2, QTableWidgetItem("New City"))
        self.table_widget.setItem(row_count, 3, QTableWidgetItem("Country"))
        
    def remove_table_row(self):
        """Remove selected table row"""
        current_row = self.table_widget.currentRow()
        if current_row >= 0:
            self.table_widget.removeRow(current_row)
            
    def clear_table(self):
        """Clear all table contents"""
        self.table_widget.setRowCount(0)
        
    def add_list_item(self):
        """Add item to list"""
        item_count = self.list_widget.count()
        new_item = QListWidgetItem(f"New Item {item_count + 1}")
        new_item.setCheckState(Qt.CheckState.Unchecked)
        self.list_widget.addItem(new_item)
        
    def remove_list_item(self):
        """Remove selected list item"""
        current_row = self.list_widget.currentRow()
        if current_row >= 0:
            self.list_widget.takeItem(current_row)
            
    def check_all_items(self):
        """Check all checkable items in the list"""
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            if item.flags() & Qt.ItemFlag.ItemIsUserCheckable:
                item.setCheckState(Qt.CheckState.Checked)