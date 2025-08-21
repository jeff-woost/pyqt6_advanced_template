"""
Main Application Window
Demonstrates comprehensive PyQt6 widget usage
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QMenuBar, QMenu, QToolBar, QStatusBar,
    QDockWidget, QAction, QMessageBox, QLabel,
    QProgressBar, QSplitter, QFrame
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QSettings, QSize
from PyQt6.QtGui import QIcon, QKeySequence, QPixmap, QFont

from src.tabs.basic_widgets_tab import BasicWidgetsTab
from src.tabs.layout_demo_tab import LayoutDemoTab
from src.tabs.input_widgets_tab import InputWidgetsTab
from src.tabs.display_widgets_tab import DisplayWidgetsTab
from src.tabs.container_widgets_tab import ContainerWidgetsTab
from src.tabs.advanced_widgets_tab import AdvancedWidgetsTab
from src.tabs.graphics_tab import GraphicsTab
from src.tabs.data_visualization_tab import DataVisualizationTab
from src.tabs.custom_widgets_tab import CustomWidgetsTab

from src.dialogs.about_dialog import AboutDialog
from src.dialogs.settings_dialog import SettingsDialog
from src.dialogs.demo_dialogs import DemoDialogsTab

from src.widgets.status_widgets import StatusPanel
from src.widgets.dock_widgets import PropertyDock, LogDock, ToolboxDock

class MainWindow(QMainWindow):
    """Main application window showcasing PyQt6 capabilities"""
    
    # Signals
    theme_changed = pyqtSignal(str)
    status_message = pyqtSignal(str, int)
    
    def __init__(self, settings_manager):
        super().__init__()
        self.settings_manager = settings_manager
        
        self.setWindowTitle("PyQt6 Comprehensive GUI Template")
        self.setMinimumSize(1200, 800)
        
        # Initialize components
        self.init_ui()
        self.setup_menus()
        self.setup_toolbars()
        self.setup_statusbar()
        self.setup_docks()
        self.setup_connections()
        self.setup_timers()
        
    def init_ui(self):
        """Initialize the main UI"""
        # Central widget with tab interface
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        layout = QVBoxLayout(self.central_widget)
        layout.setContentsMargins(5, 5, 5, 5)
        
        # Create main tab widget
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabPosition(QTabWidget.TabPosition.North)
        self.tab_widget.setMovable(True)
        self.tab_widget.setTabsClosable(False)
        
        # Add all demo tabs
        self.add_demo_tabs()
        
        layout.addWidget(self.tab_widget)
        
    def add_demo_tabs(self):
        """Add all demonstration tabs"""
        # Basic widgets
        self.basic_tab = BasicWidgetsTab()
        self.tab_widget.addTab(self.basic_tab, "Basic Widgets")
        
        # Layout demonstrations
        self.layout_tab = LayoutDemoTab()
        self.tab_widget.addTab(self.layout_tab, "Layouts")
        
        # Input widgets
        self.input_tab = InputWidgetsTab()
        self.tab_widget.addTab(self.input_tab, "Input Widgets")
        
        # Display widgets
        self.display_tab = DisplayWidgetsTab()
        self.tab_widget.addTab(self.display_tab, "Display Widgets")
        
        # Container widgets
        self.container_tab = ContainerWidgetsTab()
        self.tab_widget.addTab(self.container_tab, "Containers")
        
        # Advanced widgets
        self.advanced_tab = AdvancedWidgetsTab()
        self.tab_widget.addTab(self.advanced_tab, "Advanced")
        
        # Graphics and painting
        self.graphics_tab = GraphicsTab()
        self.tab_widget.addTab(self.graphics_tab, "Graphics")
        
        # Data visualization
        self.data_viz_tab = DataVisualizationTab()
        self.tab_widget.addTab(self.data_viz_tab, "Data Viz")
        
        # Custom widgets
        self.custom_tab = CustomWidgetsTab()
        self.tab_widget.addTab(self.custom_tab, "Custom")
        
        # Dialog demonstrations
        self.dialogs_tab = DemoDialogsTab()
        self.tab_widget.addTab(self.dialogs_tab, "Dialogs")
        
    def setup_menus(self):
        """Setup application menus"""
        menubar = self.menuBar()
        
        # File Menu
        file_menu = menubar.addMenu("&File")
        
        new_action = QAction("&New", self)
        new_action.setShortcut(QKeySequence.StandardKey.New)
        new_action.setStatusTip("Create a new file")
        file_menu.addAction(new_action)
        
        open_action = QAction("&Open", self)
        open_action.setShortcut(QKeySequence.StandardKey.Open)
        open_action.setStatusTip("Open an existing file")
        file_menu.addAction(open_action)
        
        save_action = QAction("&Save", self)
        save_action.setShortcut(QKeySequence.StandardKey.Save)
        save_action.setStatusTip("Save the current file")
        file_menu.addAction(save_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        exit_action.setStatusTip("Exit the application")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Edit Menu
        edit_menu = menubar.addMenu("&Edit")
        
        undo_action = QAction("&Undo", self)
        undo_action.setShortcut(QKeySequence.StandardKey.Undo)
        edit_menu.addAction(undo_action)
        
        redo_action = QAction("&Redo", self)
        redo_action.setShortcut(QKeySequence.StandardKey.Redo)
        edit_menu.addAction(redo_action)
        
        edit_menu.addSeparator()
        
        cut_action = QAction("Cu&t", self)
        cut_action.setShortcut(QKeySequence.StandardKey.Cut)
        edit_menu.addAction(cut_action)
        
        copy_action = QAction("&Copy", self)
        copy_action.setShortcut(QKeySequence.StandardKey.Copy)
        edit_menu.addAction(copy_action)
        
        paste_action = QAction("&Paste", self)
        paste_action.setShortcut(QKeySequence.StandardKey.Paste)
        edit_menu.addAction(paste_action)
        
        # View Menu
        view_menu = menubar.addMenu("&View")
        
        # Theme submenu
        theme_menu = view_menu.addMenu("&Theme")
        
        light_theme = QAction("&Light", self, checkable=True)
        light_theme.triggered.connect(lambda: self.change_theme("light"))
        theme_menu.addAction(light_theme)
        
        dark_theme = QAction("&Dark", self, checkable=True)
        dark_theme.triggered.connect(lambda: self.change_theme("dark"))
        theme_menu.addAction(dark_theme)
        
        auto_theme = QAction("&Auto", self, checkable=True)
        auto_theme.triggered.connect(lambda: self.change_theme("auto"))
        theme_menu.addAction(auto_theme)
        
        # Set current theme as checked
        current_theme = self.settings_manager.get_setting("appearance/theme", "dark")
        if current_theme == "light":
            light_theme.setChecked(True)
        elif current_theme == "dark":
            dark_theme.setChecked(True)
        else:
            auto_theme.setChecked(True)
            
        view_menu.addSeparator()
        
        # Dock visibility actions
        self.property_dock_action = QAction("Property Panel", self, checkable=True)
        self.property_dock_action.setChecked(True)
        view_menu.addAction(self.property_dock_action)
        
        self.log_dock_action = QAction("Log Panel", self, checkable=True)
        self.log_dock_action.setChecked(True)
        view_menu.addAction(self.log_dock_action)
        
        self.toolbox_dock_action = QAction("Toolbox Panel", self, checkable=True)
        self.toolbox_dock_action.setChecked(True)
        view_menu.addAction(self.toolbox_dock_action)
        
        view_menu.addSeparator()
        
        fullscreen_action = QAction("&Full Screen", self, checkable=True)
        fullscreen_action.setShortcut("F11")
        fullscreen_action.triggered.connect(self.toggle_fullscreen)
        view_menu.addAction(fullscreen_action)
        
        # Tools Menu
        tools_menu = menubar.addMenu("&Tools")
        
        settings_action = QAction("&Settings", self)
        settings_action.setShortcut("Ctrl+,")
        settings_action.setStatusTip("Open application settings")
        settings_action.triggered.connect(self.show_settings)
        tools_menu.addAction(settings_action)
        
        # Help Menu
        help_menu = menubar.addMenu("&Help")
        
        about_action = QAction("&About", self)
        about_action.setStatusTip("About this application")
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        about_qt_action = QAction("About &Qt", self)
        about_qt_action.setStatusTip("About Qt framework")
        about_qt_action.triggered.connect(QApplication.aboutQt)
        help_menu.addAction(about_qt_action)
        
    def setup_toolbars(self):
        """Setup application toolbars"""
        # Main toolbar
        main_toolbar = QToolBar("Main")
        main_toolbar.setMovable(True)
        main_toolbar.setIconSize(QSize(24, 24))
        self.addToolBar(main_toolbar)
        
        # File actions
        new_action = QAction("New", self)
        if os.path.exists("assets/icons/new.png"):
            new_action.setIcon(QIcon("assets/icons/new.png"))
        main_toolbar.addAction(new_action)
        
        open_action = QAction("Open", self)
        if os.path.exists("assets/icons/open.png"):
            open_action.setIcon(QIcon("assets/icons/open.png"))
        main_toolbar.addAction(open_action)
        
        save_action = QAction("Save", self)
        if os.path.exists("assets/icons/save.png"):
            save_action.setIcon(QIcon("assets/icons/save.png"))
        main_toolbar.addAction(save_action)
        
        main_toolbar.addSeparator()
        
        # Edit actions
        cut_action = QAction("Cut", self)
        copy_action = QAction("Copy", self)
        paste_action = QAction("Paste", self)
        
        main_toolbar.addAction(cut_action)
        main_toolbar.addAction(copy_action)
        main_toolbar.addAction(paste_action)
        
        main_toolbar.addSeparator()
        
        # Demo toolbar
        demo_toolbar = QToolBar("Demo")
        demo_toolbar.setMovable(True)
        self.addToolBar(demo_toolbar)
        
        demo_action1 = QAction("Demo 1", self)
        demo_action2 = QAction("Demo 2", self)
        demo_action3 = QAction("Demo 3", self)
        
        demo_toolbar.addAction(demo_action1)
        demo_toolbar.addAction(demo_action2)
        demo_toolbar.addAction(demo_action3)
        
    def setup_statusbar(self):
        """Setup status bar"""
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)
        
        # Add status panel widget
        self.status_panel = StatusPanel()
        self.statusbar.addPermanentWidget(self.status_panel)
        
        # Add progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setMaximumWidth(200)
        self.statusbar.addPermanentWidget(self.progress_bar)
        
        # Set initial message
        self.statusbar.showMessage("Ready", 2000)
        
    def setup_docks(self):
        """Setup dock widgets"""
        # Property dock
        self.property_dock = QDockWidget("Properties", self)
        self.property_dock.setAllowedAreas(
            Qt.DockWidgetArea.LeftDockWidgetArea | 
            Qt.DockWidgetArea.RightDockWidgetArea
        )
        self.property_widget = PropertyDock()
        self.property_dock.setWidget(self.property_widget)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.property_dock)
        
        # Log dock
        self.log_dock = QDockWidget("Log", self)
        self.log_dock.setAllowedAreas(
            Qt.DockWidgetArea.BottomDockWidgetArea | 
            Qt.DockWidgetArea.TopDockWidgetArea
        )
        self.log_widget = LogDock()
        self.log_dock.setWidget(self.log_widget)
        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, self.log_dock)
        
        # Toolbox dock
        self.toolbox_dock = QDockWidget("Toolbox", self)
        self.toolbox_dock.setAllowedAreas(
            Qt.DockWidgetArea.LeftDockWidgetArea | 
            Qt.DockWidgetArea.RightDockWidgetArea
        )
        self.toolbox_widget = ToolboxDock()
        self.toolbox_dock.setWidget(self.toolbox_widget)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.toolbox_dock)
        
    def setup_connections(self):
        """Setup signal connections"""
        # Connect dock visibility actions
        self.property_dock_action.toggled.connect(self.property_dock.setVisible)
        self.log_dock_action.toggled.connect(self.log_dock.setVisible)
        self.toolbox_dock_action.toggled.connect(self.toolbox_dock.setVisible)
        
        # Connect dock visibility to actions
        self.property_dock.visibilityChanged.connect(self.property_dock_action.setChecked)
        self.log_dock.visibilityChanged.connect(self.log_dock_action.setChecked)
        self.toolbox_dock.visibilityChanged.connect(self.toolbox_dock_action.setChecked)
        
        # Connect status messages
        self.status_message.connect(self.statusbar.showMessage)
        
    def setup_timers(self):
        """Setup application timers"""
        # Status update timer
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(self.update_status)
        self.status_timer.start(5000)  # Update every 5 seconds
        
    def change_theme(self, theme_name):
        """Change application theme"""
        from src.utils.theme_manager import ThemeManager
        
        ThemeManager.apply_theme(QApplication.instance(), theme_name)
        self.settings_manager.set_setting("appearance/theme", theme_name)
        self.theme_changed.emit(theme_name)
        self.statusbar.showMessage(f"Theme changed to {theme_name}", 3000)
        
    def toggle_fullscreen(self):
        """Toggle fullscreen mode"""
        if self.isFullScreen():
            self.showNormal()
        else:
            self.showFullScreen()
            
    def show_settings(self):
        """Show settings dialog"""
        dialog = SettingsDialog(self.settings_manager, self)
        dialog.exec()
        
    def show_about(self):
        """Show about dialog"""
        dialog = AboutDialog(self)
        dialog.exec()
        
    def update_status(self):
        """Update status information"""
        self.status_panel.update_status()
        
    def closeEvent(self, event):
        """Handle application close event"""
        reply = QMessageBox.question(
            self,
            "Confirm Exit",
            "Are you sure you want to exit?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()