"""
Demo Dialogs Tab
Demonstrates various dialog types
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QMessageBox, QInputDialog,
    QFileDialog, QColorDialog, QFontDialog, QProgressDialog,
    QErrorMessage, QGroupBox
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QColor

class DemoDialogsTab(QWidget):
    """Tab demonstrating various dialog types"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Message boxes
        msg_group = QGroupBox("Message Boxes")
        msg_layout = QGridLayout(msg_group)
        
        info_btn = QPushButton("Information")
        info_btn.clicked.connect(self.show_info)
        msg_layout.addWidget(info_btn, 0, 0)
        
        warning_btn = QPushButton("Warning")
        warning_btn.clicked.connect(self.show_warning)
        msg_layout.addWidget(warning_btn, 0, 1)
        
        error_btn = QPushButton("Error")
        error_btn.clicked.connect(self.show_error)
        msg_layout.addWidget(error_btn, 0, 2)
        
        question_btn = QPushButton("Question")
        question_btn.clicked.connect(self.show_question)
        msg_layout.addWidget(question_btn, 0, 3)
        
        layout.addWidget(msg_group)
        
        # Input dialogs
        input_group = QGroupBox("Input Dialogs")
        input_layout = QGridLayout(input_group)
        
        text_btn = QPushButton("Text Input")
        text_btn.clicked.connect(self.get_text)
        input_layout.addWidget(text_btn, 0, 0)
        
        int_btn = QPushButton("Integer Input")
        int_btn.clicked.connect(self.get_int)
        input_layout.addWidget(int_btn, 0, 1)
        
        double_btn = QPushButton("Double Input")
        double_btn.clicked.connect(self.get_double)
        input_layout.addWidget(double_btn, 0, 2)
        
        item_btn = QPushButton("Item Selection")
        item_btn.clicked.connect(self.get_item)
        input_layout.addWidget(item_btn, 0, 3)
        
        layout.addWidget(input_group)
        
        # File dialogs
        file_group = QGroupBox("File Dialogs")
        file_layout = QGridLayout(file_group)
        
        open_btn = QPushButton("Open File")
        open_btn.clicked.connect(self.open_file)
        file_layout.addWidget(open_btn, 0, 0)
        
        save_btn = QPushButton("Save File")
        save_btn.clicked.connect(self.save_file)
        file_layout.addWidget(save_btn, 0, 1)
        
        dir_btn = QPushButton("Select Directory")
        dir_btn.clicked.connect(self.select_directory)
        file_layout.addWidget(dir_btn, 0, 2)
        
        layout.addWidget(file_group)
        
        # Other dialogs
        other_group = QGroupBox("Other Dialogs")
        other_layout = QGridLayout(other_group)
        
        color_btn = QPushButton("Color Dialog")
        color_btn.clicked.connect(self.select_color)
        other_layout.addWidget(color_btn, 0, 0)
        
        font_btn = QPushButton("Font Dialog")
        font_btn.clicked.connect(self.select_font)
        other_layout.addWidget(font_btn, 0, 1)
        
        progress_btn = QPushButton("Progress Dialog")
        progress_btn.clicked.connect(self.show_progress)
        other_layout.addWidget(progress_btn, 0, 2)
        
        layout.addWidget(other_group)
        
        # Result display
        self.result_label = QLabel("Dialog results will appear here")
        self.result_label.setWordWrap(True)
        self.result_label.setMinimumHeight(100)
        self.result_label.setStyleSheet("border: 1px solid gray; padding: 10px; background-color: #f0f0f0;")
        layout.addWidget(self.result_label)
        
        layout.addStretch()
        
    def show_info(self):
        """Show information message box"""
        QMessageBox.information(self, "Information", "This is an information message.")
        self.result_label.setText("Information message shown")
        
    def show_warning(self):
        """Show warning message box"""
        QMessageBox.warning(self, "Warning", "This is a warning message.")
        self.result_label.setText("Warning message shown")
        
    def show_error(self):
        """Show error message box"""
        QMessageBox.critical(self, "Error", "This is an error message.")
        self.result_label.setText("Error message shown")
        
    def show_question(self):
        """Show question message box"""
        reply = QMessageBox.question(self, "Question", "Do you want to continue?",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self.result_label.setText("User clicked: Yes")
        else:
            self.result_label.setText("User clicked: No")
            
    def get_text(self):
        """Get text input"""
        text, ok = QInputDialog.getText(self, "Text Input", "Enter some text:")
        if ok and text:
            self.result_label.setText(f"Text entered: {text}")
        else:
            self.result_label.setText("Text input cancelled")
            
    def get_int(self):
        """Get integer input"""
        value, ok = QInputDialog.getInt(self, "Integer Input", "Enter a number:", 50, 0, 100)
        if ok:
            self.result_label.setText(f"Integer entered: {value}")
        else:
            self.result_label.setText("Integer input cancelled")
            
    def get_double(self):
        """Get double input"""
        value, ok = QInputDialog.getDouble(self, "Double Input", "Enter a decimal:", 3.14, 0, 100, 2)
        if ok:
            self.result_label.setText(f"Double entered: {value}")
        else:
            self.result_label.setText("Double input cancelled")
            
    def get_item(self):
        """Get item selection"""
        items = ["Option 1", "Option 2", "Option 3", "Option 4"]
        item, ok = QInputDialog.getItem(self, "Item Selection", "Select an option:", items, 0, False)
        if ok and item:
            self.result_label.setText(f"Item selected: {item}")
        else:
            self.result_label.setText("Item selection cancelled")
            
    def open_file(self):
        """Open file dialog"""
        filename, _ = QFileDialog.getOpenFileName(self, "Open File", "", 
                                                "All Files (*);;Text Files (*.txt);;Python Files (*.py)")
        if filename:
            self.result_label.setText(f"File selected: {filename}")
        else:
            self.result_label.setText("File selection cancelled")
            
    def save_file(self):
        """Save file dialog"""
        filename, _ = QFileDialog.getSaveFileName(self, "Save File", "", 
                                                "Text Files (*.txt);;Python Files (*.py);;All Files (*)")
        if filename:
            self.result_label.setText(f"Save location: {filename}")
        else:
            self.result_label.setText("Save cancelled")
            
    def select_directory(self):
        """Select directory dialog"""
        directory = QFileDialog.getExistingDirectory(self, "Select Directory")
        if directory:
            self.result_label.setText(f"Directory selected: {directory}")
        else:
            self.result_label.setText("Directory selection cancelled")
            
    def select_color(self):
        """Color selection dialog"""
        color = QColorDialog.getColor(Qt.GlobalColor.white, self, "Select Color")
        if color.isValid():
            self.result_label.setText(f"Color selected: {color.name()}")
            self.result_label.setStyleSheet(f"border: 1px solid gray; padding: 10px; background-color: {color.name()};")
        else:
            self.result_label.setText("Color selection cancelled")
            
    def select_font(self):
        """Font selection dialog"""
        font, ok = QFontDialog.getFont(QFont("Arial", 12), self, "Select Font")
        if ok:
            self.result_label.setText(f"Font selected: {font.family()}, {font.pointSize()}pt")
            self.result_label.setFont(font)
        else:
            self.result_label.setText("Font selection cancelled")
            
    def show_progress(self):
        """Show progress dialog"""
        progress = QProgressDialog("Processing...", "Cancel", 0, 100, self)
        progress.setWindowModality(Qt.WindowModality.WindowModal)
        
        timer = QTimer()
        counter = [0]  # Use list to modify from inner function
        
        def update_progress():
            counter[0] += 1
            progress.setValue(counter[0])
            if counter[0] >= 100:
                timer.stop()
                self.result_label.setText("Progress completed")
            elif progress.wasCanceled():
                timer.stop()
                self.result_label.setText("Progress cancelled")
                
        timer.timeout.connect(update_progress)
        timer.start(50)  # Update every 50ms
        
        progress.exec()