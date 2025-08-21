"""
Container Widgets Tab
Demonstrates container and grouping widgets
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QGroupBox, QTabWidget, QScrollArea, QSplitter,
    QFrame, QStackedWidget, QToolBox, QDockWidget,
    QMdiArea, QMdiSubWindow, QPushButton, QLabel,
    QTextEdit, QListWidget, QSlider, QCheckBox,
    QRadioButton, QLineEdit, QSpinBox, QProgressBar
)
from PyQt6.QtCore import Qt, QTimer

class ContainerWidgetsTab(QWidget):
    """Tab demonstrating container widgets"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Create tab widget for different container types
        container_tabs = QTabWidget()
        
        # Group boxes and frames
        container_tabs.addTab(self.create_grouping_widgets(), "Grouping")
        
        # Stacked and tabbed containers
        container_tabs.addTab(self.create_stacked_widgets(), "Stacked")
        
        # Scroll areas
        container_tabs.addTab(self.create_scroll_widgets(), "Scrolling")
        
        # Splitters and MDI
        container_tabs.addTab(self.create_advanced_containers(), "Advanced")
        
        layout.addWidget(container_tabs)
        
    def create_grouping_widgets(self):
        """Create grouping container widgets"""
        widget = QWidget()
        layout = QGridLayout(widget)
        
        # Group boxes
        group1 = QGroupBox("Checkable Group Box")
        group1.setCheckable(True)
        group1.setChecked(True)
        group1_layout = QVBoxLayout(group1)
        
        group1_layout.addWidget(QCheckBox("Option 1"))
        group1_layout.addWidget(QCheckBox("Option 2"))
        group1_layout.addWidget(QCheckBox("Option 3"))
        group1_layout.addWidget(QPushButton("Action Button"))
        
        layout.addWidget(group1, 0, 0)
        
        # Flat group box
        group2 = QGroupBox("Flat Group Box")
        group2.setFlat(True)
        group2_layout = QVBoxLayout(group2)
        
        group2_layout.addWidget(QPushButton("Button 1"))
        group2_layout.addWidget(QPushButton("Button 2"))
        group2_layout.addWidget(QPushButton("Button 3"))
        group2_layout.addWidget(QSlider(Qt.Orientation.Horizontal))
        
        layout.addWidget(group2, 0, 1)
        
        # Radio button group
        group3 = QGroupBox("Radio Button Group")
        group3_layout = QVBoxLayout(group3)
        
        radio1 = QRadioButton("Option A")
        radio2 = QRadioButton("Option B")
        radio3 = QRadioButton("Option C")
        radio1.setChecked(True)
        
        group3_layout.addWidget(radio1)
        group3_layout.addWidget(radio2)
        group3_layout.addWidget(radio3)
        group3_layout.addWidget(QLineEdit("Enter text..."))
        
        layout.addWidget(group3, 0, 2)
        
        # Frames
        frame_group = QGroupBox("Frame Examples")
        frame_layout = QHBoxLayout(frame_group)
        
        # Box frame
        box_frame = QFrame()
        box_frame.setFrameStyle(QFrame.Shape.Box | QFrame.Shadow.Raised)
        box_frame_layout = QVBoxLayout(box_frame)
        box_frame_layout.addWidget(QLabel("Box Frame"))
        box_frame_layout.addWidget(QPushButton("Button"))
        box_frame.setMinimumSize(120, 100)
        frame_layout.addWidget(box_frame)
        
        # Panel frame
        panel_frame = QFrame()
        panel_frame.setFrameStyle(QFrame.Shape.Panel | QFrame.Shadow.Sunken)
        panel_frame_layout = QVBoxLayout(panel_frame)
        panel_frame_layout.addWidget(QLabel("Panel Frame"))
        panel_frame_layout.addWidget(QSpinBox())
        panel_frame.setMinimumSize(120, 100)
        frame_layout.addWidget(panel_frame)
        
        # Styled frame
        styled_frame = QFrame()
        styled_frame.setFrameStyle(QFrame.Shape.StyledPanel | QFrame.Shadow.Raised)
        styled_frame_layout = QVBoxLayout(styled_frame)
        styled_frame_layout.addWidget(QLabel("Styled Frame"))
        styled_frame_layout.addWidget(QProgressBar())
        styled_frame.setMinimumSize(120, 100)
        frame_layout.addWidget(styled_frame)
        
        # Win panel frame
        win_frame = QFrame()
        win_frame.setFrameStyle(QFrame.Shape.WinPanel | QFrame.Shadow.Raised)
        win_frame_layout = QVBoxLayout(win_frame)
        win_frame_layout.addWidget(QLabel("Win Panel"))
        win_frame_layout.addWidget(QCheckBox("Check me"))
        win_frame.setMinimumSize(120, 100)
        frame_layout.addWidget(win_frame)
        
        layout.addWidget(frame_group, 1, 0, 1, 3)
        
        return widget
        
    def create_stacked_widgets(self):
        """Create stacked container widgets"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Tab widget demonstration
        tab_demo = QGroupBox("Tab Widget Demo")
        tab_demo_layout = QVBoxLayout(tab_demo)
        
        demo_tabs = QTabWidget()
        demo_tabs.setTabPosition(QTabWidget.TabPosition.North)
        demo_tabs.setMovable(True)
        demo_tabs.setTabsClosable(True)
        demo_tabs.tabCloseRequested.connect(self.close_tab)
        
        # Add demo tabs with different content
        for i in range(4):
            tab_widget = QWidget()
            tab_layout = QVBoxLayout(tab_widget)
            
            tab_layout.addWidget(QLabel(f"Content for Tab {i+1}"))
            
            if i == 0:
                tab_layout.addWidget(QTextEdit("This is a text editor in the first tab.\nYou can type here..."))
            elif i == 1:
                list_widget = QListWidget()
                for j in range(5):
                    list_widget.addItem(f"List item {j+1}")
                tab_layout.addWidget(list_widget)
            elif i == 2:
                sliders_layout = QHBoxLayout()
                for j in range(3):
                    slider = QSlider(Qt.Orientation.Vertical)
                    slider.setRange(0, 100)
                    slider.setValue(50)
                    sliders_layout.addWidget(slider)
                tab_layout.addLayout(sliders_layout)
            else:
                grid_layout = QGridLayout()
                for row in range(3):
                    for col in range(3):
                        btn = QPushButton(f"({row},{col})")
                        grid_layout.addWidget(btn, row, col)
                tab_layout.addLayout(grid_layout)
                
            demo_tabs.addTab(tab_widget, f"Tab {i+1}")
            
        # Add a "+" tab for adding new tabs
        add_tab_btn = QPushButton("+")
        add_tab_btn.setMaximumSize(30, 30)
        add_tab_btn.clicked.connect(lambda: self.add_new_tab(demo_tabs))
        demo_tabs.setCornerWidget(add_tab_btn)
        
        tab_demo_layout.addWidget(demo_tabs)
        layout.addWidget(tab_demo)
        
        # Stacked widget demonstration
        stack_demo = QGroupBox("Stacked Widget Demo")
        stack_demo_layout = QVBoxLayout(stack_demo)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        page_buttons = []
        for i in range(4):
            btn = QPushButton(f"Page {i+1}")
            btn.setCheckable(True)
            if i == 0:
                btn.setChecked(True)
            page_buttons.append(btn)
            button_layout.addWidget(btn)
            
        button_layout.addStretch()
        
        # Auto-cycle button
        auto_btn = QPushButton("Auto Cycle")
        auto_btn.setCheckable(True)
        auto_btn.toggled.connect(self.toggle_auto_cycle)
        button_layout.addWidget(auto_btn)
        
        stack_demo_layout.addLayout(button_layout)
        
        # Stacked widget
        self.stacked_widget = QStackedWidget()
        
        # Create pages with different content
        page_contents = [
            ("Welcome Page", "This is the welcome page with introduction text.\nClick other buttons to navigate."),
            ("Settings Page", "Configuration options would go here.\nAdjust your preferences."),
            ("Data Page", "Data visualization and tables.\nView your information."),
            ("About Page", "Information about the application.\nVersion, credits, etc.")
        ]
        
        for i, (title, content) in enumerate(page_contents):
            page = QWidget()
            page_layout = QVBoxLayout(page)
            
            title_label = QLabel(title)
            title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin: 20px;")
            page_layout.addWidget(title_label)
            
            if i == 1:  # Settings page with controls
                page_layout.addWidget(QLabel("Theme:"))
                theme_combo = QComboBox()
                theme_combo.addItems(["Light", "Dark", "Auto"])
                page_layout.addWidget(theme_combo)
                
                page_layout.addWidget(QLabel("Font Size:"))
                font_slider = QSlider(Qt.Orientation.Horizontal)
                font_slider.setRange(8, 24)
                font_slider.setValue(12)
                page_layout.addWidget(font_slider)
                
            elif i == 2:  # Data page with progress bars
                for j in range(3):
                    page_layout.addWidget(QLabel(f"Data Set {j+1}:"))
                    progress = QProgressBar()
                    progress.setValue((j+1) * 25)
                    page_layout.addWidget(progress)
            else:
                content_label = QLabel(content)
                content_label.setWordWrap(True)
                content_label.setStyleSheet("margin: 20px;")
                page_layout.addWidget(content_label)
                
            page_layout.addStretch()
            self.stacked_widget.addWidget(page)
            
        stack_demo_layout.addWidget(self.stacked_widget)
        
        # Connect buttons to pages
        for i, btn in enumerate(page_buttons):
            btn.clicked.connect(lambda checked, index=i: self.switch_page(index, page_buttons))
            
        self.page_buttons = page_buttons
        layout.addWidget(stack_demo)
        
        return widget
        
    def create_scroll_widgets(self):
        """Create scroll area widgets"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        
        # Basic scroll area
        scroll_group1 = QGroupBox("Vertical Scroll Area")
        scroll_group1_layout = QVBoxLayout(scroll_group1)
        
        scroll_area1 = QScrollArea()
        scroll_content1 = QWidget()
        scroll_content1_layout = QVBoxLayout(scroll_content1)
        
        # Add many widgets to demonstrate scrolling
        for i in range(25):
            if i % 5 == 0:
                scroll_content1_layout.addWidget(QLabel(f"--- Section {i//5 + 1} ---"))
            btn = QPushButton(f"Button {i+1}")
            if i % 3 == 0:
                btn.setStyleSheet("background-color: lightblue;")
            scroll_content1_layout.addWidget(btn)
            
        scroll_area1.setWidget(scroll_content1)
        scroll_area1.setWidgetResizable(True)
        scroll_area1.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        scroll_group1_layout.addWidget(scroll_area1)
        
        layout.addWidget(scroll_group1)
        
        # Horizontal scroll area
        scroll_group2 = QGroupBox("Horizontal Scroll Area")
        scroll_group2_layout = QVBoxLayout(scroll_group2)
        
        scroll_area2 = QScrollArea()
        scroll_content2 = QWidget()
        scroll_content2_layout = QHBoxLayout(scroll_content2)
        
        # Add wide content
        for i in range(15):
            btn = QPushButton(f"Wide Button {i+1}")
            btn.setMinimumWidth(120)
            scroll_content2_layout.addWidget(btn)
            
        scroll_area2.setWidget(scroll_content2)
        scroll_area2.setWidgetResizable(True)
        scroll_area2.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        scroll_group2_layout.addWidget(scroll_area2)
        
        layout.addWidget(scroll_group2)
        
        # Scroll area with large content (both directions)
        scroll_group3 = QGroupBox("2D Scroll Area")
        scroll_group3_layout = QVBoxLayout(scroll_group3)
        
        scroll_area3 = QScrollArea()
        
        # Create a large widget
        large_widget = QWidget()
        large_widget.setMinimumSize(1000, 800)
        large_layout = QGridLayout(large_widget)
        
        for row in range(20):
            for col in range(15):
                btn = QPushButton(f"R{row}C{col}")
                btn.setMaximumSize(60, 30)
                large_layout.addWidget(btn, row, col)
                
        scroll_area3.setWidget(large_widget)
        scroll_area3.setWidgetResizable(False)  # Keep original size
        scroll_group3_layout.addWidget(scroll_area3)
        
        layout.addWidget(scroll_group3)
        
        return widget
        
    def create_advanced_containers(self):
        """Create advanced container widgets"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Splitter demonstration
        splitter_group = QGroupBox("Splitter Widget")
        splitter_layout = QVBoxLayout(splitter_group)
        
        main_splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left panel
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.addWidget(QLabel("Left Panel"))
        
        left_list = QListWidget()
        for i in range(10):
            left_list.addItem(f"Item {i+1}")
        left_layout.addWidget(left_list)
        
        left_buttons = QHBoxLayout()
        left_buttons.addWidget(QPushButton("Add"))
        left_buttons.addWidget(QPushButton("Remove"))
        left_layout.addLayout(left_buttons)
        
        main_splitter.addWidget(left_panel)
        
        # Right splitter (vertical)
        right_splitter = QSplitter(Qt.Orientation.Vertical)
        
        # Top right panel
        top_right = QWidget()
        top_right_layout = QVBoxLayout(top_right)
        top_right_layout.addWidget(QLabel("Top Right Panel"))
        
        text_edit = QTextEdit("This is a text editor area...\nYou can type here.\n\nThe splitters allow you to resize the panels.")
        top_right_layout.addWidget(text_edit)
        
        right_splitter.addWidget(top_right)
        
        # Bottom right panel
        bottom_right = QWidget()
        bottom_right_layout = QVBoxLayout(bottom_right)
        bottom_right_layout.addWidget(QLabel("Bottom Right Panel"))
        
        controls_layout = QGridLayout()
        controls_layout.addWidget(QLabel("Control 1:"), 0, 0)
        controls_layout.addWidget(QSlider(Qt.Orientation.Horizontal), 0, 1)
        controls_layout.addWidget(QLabel("Control 2:"), 1, 0)
        controls_layout.addWidget(QSpinBox(), 1, 1)
        controls_layout.addWidget(QLabel("Control 3:"), 2, 0)
        controls_layout.addWidget(QCheckBox("Enable feature"), 2, 1)
        
        bottom_right_layout.addLayout(controls_layout)
        right_splitter.addWidget(bottom_right)
        
        main_splitter.addWidget(right_splitter)
        main_splitter.setSizes([250, 500])
        
        splitter_layout.addWidget(main_splitter)
        layout.addWidget(splitter_group)
        
        # Tool box demonstration
        toolbox_group = QGroupBox("Tool Box Widget")
        toolbox_layout = QVBoxLayout(toolbox_group)
        
        toolbox = QToolBox()
        
        # Tool box pages
        # Page 1 - Drawing tools
        page1 = QWidget()
        page1_layout = QVBoxLayout(page1)
        drawing_tools = ["Select", "Pen", "Brush", "Rectangle", "Circle", "Line", "Text"]
        for tool in drawing_tools:
            btn = QPushButton(tool)
            btn.setCheckable(True)
            if tool == "Select":
                btn.setChecked(True)
            page1_layout.addWidget(btn)
        page1_layout.addStretch()
        toolbox.addItem(page1, "Drawing Tools")
        
        # Page 2 - Settings
        page2 = QWidget()
        page2_layout = QVBoxLayout(page2)
        
        page2_layout.addWidget(QLabel("Line Width:"))
        width_slider = QSlider(Qt.Orientation.Horizontal)
        width_slider.setRange(1, 10)
        width_slider.setValue(2)
        page2_layout.addWidget(width_slider)
        
        page2_layout.addWidget(QLabel("Opacity:"))
        opacity_slider = QSlider(Qt.Orientation.Horizontal)
        opacity_slider.setRange(0, 100)
        opacity_slider.setValue(100)
        page2_layout.addWidget(opacity_slider)
        
        page2_layout.addWidget(QCheckBox("Anti-aliasing"))
        page2_layout.addWidget(QCheckBox("Show grid"))
        page2_layout.addWidget(QCheckBox("Snap to grid"))
        page2_layout.addStretch()
        
        toolbox.addItem(page2, "Settings")
        
        # Page 3 - Colors
        page3 = QWidget()
        page3_layout = QGridLayout(page3)
        
        colors = ["Red", "Green", "Blue", "Yellow", "Cyan", "Magenta", "Black", "White"]
        for i, color in enumerate(colors):
            btn = QPushButton(color)
            btn.setStyleSheet(f"background-color: {color.lower()}; color: {'white' if color in ['Black', 'Blue'] else 'black'};")
            page3_layout.addWidget(btn, i // 2, i % 2)
            
        toolbox.addItem(page3, "Colors")
        
        # Page 4 - Actions
        page4 = QWidget()
        page4_layout = QVBoxLayout(page4)
        
        actions = ["New", "Open", "Save", "Export", "Print", "Clear Canvas"]
        for action in actions:
            btn = QPushButton(action)
            page4_layout.addWidget(btn)
        page4_layout.addStretch()
        
        toolbox.addItem(page4, "Actions")
        
        toolbox_layout.addWidget(toolbox)
        layout.addWidget(toolbox_group)
        
        return widget
        
    def close_tab(self, index):
        """Close tab at given index"""
        sender = self.sender()
        if sender.count() > 1:  # Don't close if it's the last tab
            sender.removeTab(index)
            
    def add_new_tab(self, tab_widget):
        """Add a new tab to the tab widget"""
        new_tab = QWidget()
        new_layout = QVBoxLayout(new_tab)
        
        new_layout.addWidget(QLabel(f"New Tab {tab_widget.count()}"))
        new_layout.addWidget(QTextEdit("This is a dynamically added tab."))
        
        tab_widget.addTab(new_tab, f"New {tab_widget.count()}")
        tab_widget.setCurrentIndex(tab_widget.count() - 1)
        
    def switch_page(self, index, buttons):
        """Switch to page at index"""
        self.stacked_widget.setCurrentIndex(index)
        
        # Update button states
        for i, btn in enumerate(buttons):
            btn.setChecked(i == index)
            
    def toggle_auto_cycle(self, enabled):
        """Toggle automatic page cycling"""
        if enabled:
            if not hasattr(self, 'cycle_timer'):
                self.cycle_timer = QTimer()
                self.cycle_timer.timeout.connect(self.cycle_pages)
            self.cycle_timer.start(2000)  # Change page every 2 seconds
        else:
            if hasattr(self, 'cycle_timer'):
                self.cycle_timer.stop()
                
    def cycle_pages(self):
        """Cycle through pages automatically"""
        current_index = self.stacked_widget.currentIndex()
        next_index = (current_index + 1) % self.stacked_widget.count()
        self.switch_page(next_index, self.page_buttons)