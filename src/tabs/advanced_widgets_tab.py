"""
Advanced Widgets Tab
Demonstrates advanced PyQt6 widgets
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QTabWidget, QGroupBox, QLabel, QPushButton,
    QFileSystemModel, QTreeView, QListView,
    QColumnView, QUndoView, QUndoStack, QUndoCommand,
    QColorDialog, QFontDialog, QInputDialog, QMessageBox,
    QProgressDialog, QWizard, QWizardPage, QLineEdit,
    QComboBox, QSpinBox, QTextEdit, QApplication,
    QHeaderView, QAbstractItemView, QCheckBox, QRadioButton
)
from PyQt6.QtCore import Qt, QDir, QModelIndex, QTimer, QDateTime, pyqtSignal
from PyQt6.QtGui import QStandardItemModel, QStandardItem, QColor, QFont, QPixmap
import os
import random

class SimpleCommand(QUndoCommand):
    """Simple undo command for demonstration"""
    
    def __init__(self, text_edit, old_text, new_text):
        super().__init__()
        self.text_edit = text_edit
        self.old_text = old_text
        self.new_text = new_text
        self.setText("Change text")
        
    def undo(self):
        self.text_edit.setPlainText(self.old_text)
        
    def redo(self):
        self.text_edit.setPlainText(self.new_text)

class ColorCommand(QUndoCommand):
    """Color change command for undo/redo"""
    
    def __init__(self, label, old_color, new_color):
        super().__init__()
        self.label = label
        self.old_color = old_color
        self.new_color = new_color
        self.setText(f"Change color to {new_color}")
        
    def undo(self):
        self.label.setStyleSheet(f"background-color: {self.old_color}; padding: 10px; border: 1px solid black;")
        
    def redo(self):
        self.label.setStyleSheet(f"background-color: {self.new_color}; padding: 10px; border: 1px solid black;")

class SetupWizardPage1(QWizardPage):
    """First page of the setup wizard"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setTitle("Welcome")
        self.setSubTitle("Welcome to the PyQt6 Setup Wizard")
        
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("This wizard will help you configure the application."))
        layout.addWidget(QLabel("Please click Next to continue."))
        
        # Optional checkbox to show on completion page
        self.show_finish_check = QCheckBox("Show finish message")
        self.show_finish_check.setChecked(True)
        self.registerField("showFinishMessage", self.show_finish_check)
        layout.addWidget(self.show_finish_check)

class SetupWizardPage2(QWizardPage):
    """Second page of the setup wizard"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setTitle("User Information")
        self.setSubTitle("Please provide your information")
        
        layout = QVBoxLayout(self)
        
        layout.addWidget(QLabel("Name:"))
        self.name_edit = QLineEdit()
        layout.addWidget(self.name_edit)
        self.registerField("username*", self.name_edit)  # Mandatory field
        
        layout.addWidget(QLabel("Email:"))
        self.email_edit = QLineEdit()
        layout.addWidget(self.email_edit)
        self.registerField("email", self.email_edit)
        
        # Role selection
        layout.addWidget(QLabel("Role:"))
        self.role_combo = QComboBox()
        self.role_combo.addItems(["Developer", "Designer", "Manager", "Other"])
        layout.addWidget(self.role_combo)
        self.registerField("role", self.role_combo, "currentText")

class SetupWizardPage3(QWizardPage):
    """Third page of the setup wizard"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setTitle("Settings")
        self.setSubTitle("Configure application settings")
        
        layout = QVBoxLayout(self)
        
        # Theme selection
        theme_group = QGroupBox("Theme")
        theme_layout = QVBoxLayout(theme_group)
        
        self.light_radio = QRadioButton("Light")
        self.dark_radio = QRadioButton("Dark")
        self.auto_radio = QRadioButton("Auto")
        self.dark_radio.setChecked(True)
        
        theme_layout.addWidget(self.light_radio)
        theme_layout.addWidget(self.dark_radio)
        theme_layout.addWidget(self.auto_radio)
        
        layout.addWidget(theme_group)
        
        self.registerField("lightTheme", self.light_radio)
        self.registerField("darkTheme", self.dark_radio)
        self.registerField("autoTheme", self.auto_radio)
        
        # Auto-save settings
        self.autosave_check = QCheckBox("Enable auto-save")
        self.autosave_check.setChecked(True)
        layout.addWidget(self.autosave_check)
        self.registerField("autosave", self.autosave_check)
        
        # Update check
        self.update_check = QCheckBox("Check for updates on startup")
        self.update_check.setChecked(True)
        layout.addWidget(self.update_check)
        self.registerField("checkUpdates", self.update_check)

class SetupWizardPage4(QWizardPage):
    """Fourth page of the setup wizard (conclusion)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setTitle("Completed")
        self.setSubTitle("Setup is now complete")
        
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Thank you for configuring the application."))
        layout.addWidget(QLabel("Click Finish to close this wizard."))
        
        self.summary_label = QLabel()
        layout.addWidget(self.summary_label)
        
    def initializePage(self):
        """Called when the page is shown"""
        # Access fields from previous pages
        username = self.field("username")
        role = self.field("role")
        theme = "Light" if self.field("lightTheme") else "Dark" if self.field("darkTheme") else "Auto"
        
        self.summary_label.setText(f"""
        <b>Summary:</b><br>
        User: {username}<br>
        Role: {role}<br>
        Theme: {theme}<br>
        Auto-save: {"Enabled" if self.field("autosave") else "Disabled"}<br>
        Check Updates: {"Enabled" if self.field("checkUpdates") else "Disabled"}
        """)

class AdvancedWidgetsTab(QWidget):
    """Tab demonstrating advanced PyQt6 widgets"""
    
    def __init__(self):
        super().__init__()
        self.undo_stack = QUndoStack()
        self.current_color = "white"
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Create tab widget for different advanced categories
        advanced_tabs = QTabWidget()
        
        # Model/View widgets
        advanced_tabs.addTab(self.create_model_view_widgets(), "Model/View")
        
        # Dialog widgets
        advanced_tabs.addTab(self.create_dialog_widgets(), "Dialogs")
        
        # Undo framework
        advanced_tabs.addTab(self.create_undo_widgets(), "Undo Framework")
        
        # Wizard demo
        advanced_tabs.addTab(self.create_wizard_demo(), "Wizard Demo")
        
        layout.addWidget(advanced_tabs)
        
    def create_model_view_widgets(self):
        """Create model/view widgets"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # File system model section
        fs_group = QGroupBox("File System Model")
        fs_layout = QHBoxLayout(fs_group)
        
        # Create file system model
        self.fs_model = QFileSystemModel()
        self.fs_model.setRootPath(QDir.rootPath())
        
        # Tree view
        tree_view = QTreeView()
        tree_view.setModel(self.fs_model)
        tree_view.setRootIndex(self.fs_model.index(QDir.homePath()))
        tree_view.setHeaderHidden(False)
        tree_view.setMaximumWidth(300)
        tree_view.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        
        # Hide all columns except the first one for cleaner display
        for i in range(1, self.fs_model.columnCount()):
            tree_view.hideColumn(i)
            
        fs_layout.addWidget(tree_view)
        
        # List view
        list_view = QListView()
        list_view.setModel(self.fs_model)
        list_view.setRootIndex(self.fs_model.index(QDir.homePath()))
        list_view.setMaximumWidth(200)
        fs_layout.addWidget(list_view)
        
        # Column view
        column_view = QColumnView()
        column_view.setModel(self.fs_model)
        column_view.setRootIndex(self.fs_model.index(QDir.homePath()))
        fs_layout.addWidget(column_view)
        
        # Connect views to update each other
        tree_view.selectionModel().currentChanged.connect(
            lambda current, previous: self.sync_views(current, [list_view, column_view])
        )
        
        layout.addWidget(fs_group)
        
        # Custom model section
        custom_group = QGroupBox("Custom Standard Model")
        custom_layout = QVBoxLayout(custom_group)
        
        # Create standard item model
        self.standard_model = QStandardItemModel(6, 4)
        self.standard_model.setHorizontalHeaderLabels(['Name', 'Type', 'Size', 'Modified'])
        
        # Populate model with sample data
        data = [
            ['Document.pdf', 'PDF', '1.2 MB', '2024-01-15'],
            ['Image.png', 'PNG', '850 KB', '2024-01-14'],
            ['Spreadsheet.xlsx', 'Excel', '2.1 MB', '2024-01-13'],
            ['Presentation.pptx', 'PowerPoint', '5.7 MB', '2024-01-12'],
            ['Video.mp4', 'Video', '45.2 MB', '2024-01-11'],
            ['Archive.zip', 'Archive', '12.8 MB', '2024-01-10']
        ]
        
        for row, row_data in enumerate(data):
            for col, value in enumerate(row_data):
                item = QStandardItem(value)
                if col == 0:  # Make first column checkable
                    item.setCheckable(True)
                    item.setCheckState(Qt.CheckState.Unchecked if row % 2 else Qt.CheckState.Checked)
                self.standard_model.setItem(row, col, item)
        
        # Tree view for custom model
        custom_tree = QTreeView()
        custom_tree.setModel(self.standard_model)
        custom_tree.setMaximumHeight(200)
        custom_tree.setAlternatingRowColors(True)
        custom_tree.setSortingEnabled(True)
        custom_tree.header().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        custom_layout.addWidget(custom_tree)
        
        # Model controls
        model_controls = QHBoxLayout()
        
        add_row_btn = QPushButton("Add Row")
        add_row_btn.clicked.connect(self.add_model_row)
        model_controls.addWidget(add_row_btn)
        
        remove_row_btn = QPushButton("Remove Selected")
        remove_row_btn.clicked.connect(lambda: self.remove_model_row(custom_tree))
        model_controls.addWidget(remove_row_btn)
        
        check_all_btn = QPushButton("Check All")
        check_all_btn.clicked.connect(self.check_all_model_items)
        model_controls.addWidget(check_all_btn)
        
        model_controls.addStretch()
        
        custom_layout.addLayout(model_controls)
        layout.addWidget(custom_group)
        
        return widget
        
    def create_dialog_widgets(self):
        """Create dialog demonstration widgets"""
        widget = QWidget()
        layout = QGridLayout(widget)
        
        # Color dialog
        color_btn = QPushButton("Color Dialog")
        color_btn.clicked.connect(self.show_color_dialog)
        layout.addWidget(color_btn, 0, 0)
        
        self.color_label = QLabel("Selected Color")
        self.color_label.setStyleSheet("background-color: white; border: 1px solid black; padding: 10px;")
        layout.addWidget(self.color_label, 0, 1)
        
        # Font dialog
        font_btn = QPushButton("Font Dialog")
        font_btn.clicked.connect(self.show_font_dialog)
        layout.addWidget(font_btn, 1, 0)
        
        self.font_label = QLabel("Sample Text")
        self.font_label.setStyleSheet("border: 1px solid black; padding: 10px;")
        layout.addWidget(self.font_label, 1, 1)
        
        # Input dialogs
        text_input_btn = QPushButton("Text Input Dialog")
        text_input_btn.clicked.connect(self.show_text_input)
        layout.addWidget(text_input_btn, 2, 0)
        
        self.input_result_label = QLabel("Input results appear here")
        self.input_result_label.setStyleSheet("border: 1px solid gray; padding: 10px;")
        layout.addWidget(self.input_result_label, 2, 1)
        
        int_input_btn = QPushButton("Integer Input Dialog")
        int_input_btn.clicked.connect(self.show_int_input)
        layout.addWidget(int_input_btn, 3, 0)
        
        double_input_btn = QPushButton("Double Input Dialog")
        double_input_btn.clicked.connect(self.show_double_input)
        layout.addWidget(double_input_btn, 4, 0)
        
        item_input_btn = QPushButton("Item Selection Dialog")
        item_input_btn.clicked.connect(self.show_item_input)
        layout.addWidget(item_input_btn, 5, 0)
        
        # Message boxes
        info_btn = QPushButton("Information Message")
        info_btn.clicked.connect(self.show_info_message)
        layout.addWidget(info_btn, 2, 2)
        
        warning_btn = QPushButton("Warning Message")
        warning_btn.clicked.connect(self.show_warning_message)
        layout.addWidget(warning_btn, 3, 2)
        
        error_btn = QPushButton("Error Message")
        error_btn.clicked.connect(self.show_error_message)
        layout.addWidget(error_btn, 4, 2)
        
        question_btn = QPushButton("Question Message")
        question_btn.clicked.connect(self.show_question_message)
        layout.addWidget(question_btn, 5, 2)
        
        # Progress dialog
        progress_btn = QPushButton("Progress Dialog")
        progress_btn.clicked.connect(self.show_progress_dialog)
        layout.addWidget(progress_btn, 6, 0)
        
        # Multiple progress dialogs
        multi_progress_btn = QPushButton("Multiple Progress")
        multi_progress_btn.clicked.connect(self.show_multiple_progress)
        layout.addWidget(multi_progress_btn, 6, 1)
        
        return widget
        
    def create_undo_widgets(self):
        """Create undo framework widgets"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        
        # Left side - text edit with undo
        left_group = QGroupBox("Text Undo/Redo Demo")
        left_layout = QVBoxLayout(left_group)
        
        # Controls
        controls_layout = QHBoxLayout()
        
        undo_btn = QPushButton("Undo")
        undo_btn.clicked.connect(self.undo_stack.undo)
        undo_btn.setEnabled(False)
        controls_layout.addWidget(undo_btn)
        
        redo_btn = QPushButton("Redo")
        redo_btn.clicked.connect(self.undo_stack.redo)
        redo_btn.setEnabled(False)
        controls_layout.addWidget(redo_btn)
        
        change_text_btn = QPushButton("Make Text Change")
        change_text_btn.clicked.connect(self.make_text_change)
        controls_layout.addWidget(change_text_btn)
        
        clear_stack_btn = QPushButton("Clear History")
        clear_stack_btn.clicked.connect(self.undo_stack.clear)
        controls_layout.addWidget(clear_stack_btn)
        
        left_layout.addLayout(controls_layout)
        
        # Text edit
        self.undo_text_edit = QTextEdit()
        self.undo_text_edit.setPlainText("Original text content.\nModify this text to test undo/redo functionality.\n\nClick 'Make Text Change' to add changes to the undo stack.")
        left_layout.addWidget(self.undo_text_edit)
        
        # Connect undo stack signals
        self.undo_stack.canUndoChanged.connect(undo_btn.setEnabled)
        self.undo_stack.canRedoChanged.connect(redo_btn.setEnabled)
        
        layout.addWidget(left_group)
        
        # Middle - Color change demo
        middle_group = QGroupBox("Color Undo/Redo Demo")
        middle_layout = QVBoxLayout(middle_group)
        
        color_controls = QHBoxLayout()
        
        change_color_btn = QPushButton("Change Color")
        change_color_btn.clicked.connect(self.make_color_change)
        color_controls.addWidget(change_color_btn)
        
        random_color_btn = QPushButton("Random Color")
        random_color_btn.clicked.connect(self.make_random_color_change)
        color_controls.addWidget(random_color_btn)
        
        middle_layout.addLayout(color_controls)
        
        self.color_demo_label = QLabel("Color Demo Area")
        self.color_demo_label.setStyleSheet("background-color: white; padding: 20px; border: 1px solid black;")
        self.color_demo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.color_demo_label.setMinimumHeight(100)
        middle_layout.addWidget(self.color_demo_label)
        
        # Undo stack info
        info_layout = QVBoxLayout()
        
        self.undo_info_label = QLabel("Undo Stack Info:")
        info_layout.addWidget(self.undo_info_label)
        
        self.stack_info_label = QLabel("Commands: 0")
        info_layout.addWidget(self.stack_info_label)
        
        # Update info when stack changes
        self.undo_stack.indexChanged.connect(self.update_stack_info)
        
        middle_layout.addLayout(info_layout)
        layout.addWidget(middle_group)
        
        # Right side - undo view
        right_group = QGroupBox("Undo History")
        right_layout = QVBoxLayout(right_group)
        
        self.undo_view = QUndoView(self.undo_stack)
        self.undo_view.setEmptyLabel("No commands")
        right_layout.addWidget(self.undo_view)
        
        layout.addWidget(right_group)
        
        return widget
        
    def create_wizard_demo(self):
        """Create wizard demonstration"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        wizard_group = QGroupBox("Wizard Demo")
        wizard_layout = QVBoxLayout(wizard_group)
        
        wizard_layout.addWidget(QLabel("Click the button below to launch a sample wizard:"))
        
        launch_wizard_btn = QPushButton("Launch Setup Wizard")
        launch_wizard_btn.clicked.connect(self.launch_wizard)
        wizard_layout.addWidget(launch_wizard_btn)
        
        wizard_layout.addWidget(QLabel("Wizards are useful for:"))
        wizard_layout.addWidget(QLabel("• Multi-step configuration processes"))
        wizard_layout.addWidget(QLabel("• Installation procedures"))
        wizard_layout.addWidget(QLabel("• Data import/export workflows"))
        wizard_layout.addWidget(QLabel("• User onboarding"))
        
        wizard_layout.addStretch()
        layout.addWidget(wizard_group)
        
        return widget
    
    def sync_views(self, current, views):
        """Synchronize views to show the same directory"""
        if current.isValid():
            for view in views:
                view.setRootIndex(current)
        return
    
    def add_model_row(self):
        """Add a row to the custom model"""
        row = self.standard_model.rowCount()
        
        file_types = ["Document", "Image", "Video", "Audio", "Archive"]
        extensions = [".txt", ".jpg", ".mp4", ".mp3", ".zip"]
        sizes = ["45 KB", "1.2 MB", "8.5 MB", "3.7 MB", "2.1 MB"]
        
        # Choose random values
        idx = random.randint(0, len(file_types) - 1)
        file_name = f"New{file_types[idx]}{extensions[idx]}"
        
        # Add items to model
        self.standard_model.insertRow(row)
        self.standard_model.setItem(row, 0, QStandardItem(file_name))
        self.standard_model.setItem(row, 1, QStandardItem(file_types[idx]))
        self.standard_model.setItem(row, 2, QStandardItem(sizes[idx]))
        self.standard_model.setItem(row, 3, QStandardItem(QDateTime.currentDateTime().toString("yyyy-MM-dd")))
        
        # Make first column checkable
        self.standard_model.item(row, 0).setCheckable(True)
        return
    
    def remove_model_row(self, view):
        """Remove selected row from model"""
        indexes = view.selectedIndexes()
        if indexes:
            # Get the row of the first selected item (since rows might have multiple columns selected)
            row = indexes[0].row()
            self.standard_model.removeRow(row)
        return
    
    def check_all_model_items(self):
        """Check all checkable items in model"""
        for row in range(self.standard_model.rowCount()):
            item = self.standard_model.item(row, 0)
            if item and item.isCheckable():
                item.setCheckState(Qt.CheckState.Checked)
        return
    
    def show_color_dialog(self):
        """Show color selection dialog"""
        color = QColorDialog.getColor(QColor(self.current_color), self, "Select Color")
        if color.isValid():
            self.color_label.setStyleSheet(f"background-color: {color.name()}; border: 1px solid black; padding: 10px;")
            self.color_label.setText(f"Selected: {color.name()}")
            self.current_color = color.name()
        return
    
    def show_font_dialog(self):
        """Show font selection dialog"""
        font, ok = QFontDialog.getFont(self.font_label.font(), self, "Select Font")
        if ok:
            self.font_label.setFont(font)
            self.font_label.setText(f"Font: {font.family()} {font.pointSize()}pt")
        return
    
    def show_text_input(self):
        """Show text input dialog"""
        text, ok = QInputDialog.getText(self, "Text Input", "Enter some text:")
        if ok:
            self.input_result_label.setText(f"Text input: \"{text}\"")
        return
    
    def show_int_input(self):
        """Show integer input dialog"""
        value, ok = QInputDialog.getInt(self, "Integer Input", "Enter a number:", 25, 0, 100)
        if ok:
            self.input_result_label.setText(f"Integer input: {value}")
        return
    
    def show_double_input(self):
        """Show double input dialog"""
        value, ok = QInputDialog.getDouble(self, "Double Input", "Enter a decimal:", 3.14, 0, 100, 2)
        if ok:
            self.input_result_label.setText(f"Double input: {value}")
        return
    
    def show_item_input(self):
        """Show item selection dialog"""
        items = ["Option 1", "Option 2", "Option 3", "Option 4", "Option 5"]
        item, ok = QInputDialog.getItem(self, "Item Selection", "Select an item:", items, 0, False)
        if ok:
            self.input_result_label.setText(f"Selected item: {item}")
        return
    
    def show_info_message(self):
        """Show information message box"""
        QMessageBox.information(self, "Information", "This is an information message.")
        return
    
    def show_warning_message(self):
        """Show warning message box"""
        QMessageBox.warning(self, "Warning", "This is a warning message.")
        return
    
    def show_error_message(self):
        """Show error message box"""
        QMessageBox.critical(self, "Error", "This is an error message.")
        return
    
    def show_question_message(self):
        """Show question message box"""
        reply = QMessageBox.question(
            self, "Question", 
            "Do you want to continue?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.input_result_label.setText("Question result: Yes")
        else:
            self.input_result_label.setText("Question result: No")
        return
    
    def show_progress_dialog(self):
        """Show progress dialog"""
        progress = QProgressDialog("Processing operation...", "Cancel", 0, 100, self)
        progress.setWindowModality(Qt.WindowModality.WindowModal)
        progress.setWindowTitle("Progress Dialog")
        
        # Use a timer to simulate progress
        self.progress_counter = 0
        
        timer = QTimer(self)
        
        def update_progress():
            self.progress_counter += 1
            progress.setValue(self.progress_counter)
            
            if self.progress_counter >= 100 or progress.wasCanceled():
                timer.stop()
        
        timer.timeout.connect(update_progress)
        timer.start(40)  # 40ms per step = ~4 seconds total
        
        progress.exec()
        return
    
    def show_multiple_progress(self):
        """Show multiple progress operations"""
        progress = QProgressDialog("Processing multiple operations...", "Cancel", 0, 100, self)
        progress.setWindowModality(Qt.WindowModality.WindowModal)
        progress.setWindowTitle("Multiple Operations")
        
        # Simulate 5 operations at 20% each
        self.multi_counter = 0
        self.op_counter = 0
        
        timer = QTimer(self)
        
        def update_multi_progress():
            self.multi_counter += 1
            
            if self.multi_counter >= 20:  # Each operation takes 20 steps
                self.multi_counter = 0
                self.op_counter += 1
                progress.setLabelText(f"Operation {self.op_counter+1} of 5...")
            
            progress.setValue(self.op_counter * 20 + self.multi_counter)
            
            if self.op_counter >= 5 or progress.wasCanceled():
                timer.stop()
        
        timer.timeout.connect(update_multi_progress)
        timer.start(50)
        
        progress.exec()
        return
    
    def make_text_change(self):
        """Make a change to the text for undo demonstration"""
        old_text = self.undo_text_edit.toPlainText()
        new_text = old_text + f"\nAdded text at {QDateTime.currentDateTime().toString('HH:mm:ss')}"
        
        command = SimpleCommand(self.undo_text_edit, old_text, new_text)
        self.undo_stack.push(command)
        return
    
    def make_color_change(self):
        """Change color with undo support"""
        old_color = self.current_color
        color = QColorDialog.getColor(QColor(old_color), self, "Select Color")
        
        if color.isValid():
            self.current_color = color.name()
            command = ColorCommand(self.color_demo_label, old_color, color.name())
            self.undo_stack.push(command)
        return
    
    def make_random_color_change(self):
        """Apply a random color change with undo support"""
        old_color = self.current_color
        colors = ["#FF5733", "#33FF57", "#3357FF", "#F3FF33", "#FF33F3", "#33FFF3"]
        new_color = random.choice(colors)
        
        # Make sure new color is different
        while new_color == old_color and len(colors) > 1:
            new_color = random.choice(colors)
            
        self.current_color = new_color
        command = ColorCommand(self.color_demo_label, old_color, new_color)
        self.undo_stack.push(command)
        return
    
    def update_stack_info(self, index):
        """Update undo stack info display"""
        count = self.undo_stack.count()
        self.stack_info_label.setText(f"Commands: {count}")
        
        if count > 0:
            current = self.undo_stack.index()
            text = f"Current: {current+1} / {count}"
            if current < count - 1:
                text += f" (Can redo {count - current - 1})"
                
            self.undo_info_label.setText(text)
        else:
            self.undo_info_label.setText("Undo Stack Info:")
        return
    
    def launch_wizard(self):
        """Launch the setup wizard"""
        wizard = QWizard(self)
        wizard.setWindowTitle("Setup Wizard")
        wizard.setWizardStyle(QWizard.WizardStyle.ModernStyle)
        
        # Set minimum size
        wizard.setMinimumSize(600, 400)
        
        # Add wizard pages
        wizard.addPage(SetupWizardPage1())
        wizard.addPage(SetupWizardPage2())
        wizard.addPage(SetupWizardPage3())
        wizard.addPage(SetupWizardPage4())
        
        # Run wizard
        wizard.exec()
        return