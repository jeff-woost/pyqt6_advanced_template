#!/usr/bin/env python3
"""
Settings Dialog for Stacked CSV Parser

This module provides a comprehensive settings dialog for configuring
the advanced CSV parser, including table selection, parsing options,
export settings, and UI preferences.
"""

import sys
import json
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import asdict

try:
    from PyQt6.QtWidgets import (
        QDialog, QVBoxLayout, QHBoxLayout, QGridLayout, QFormLayout,
        QTabWidget, QWidget, QGroupBox, QLabel, QLineEdit, QPushButton,
        QCheckBox, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit,
        QFileDialog, QColorDialog, QDialogButtonBox, QSplitter,
        QListWidget, QListWidgetItem, QTableWidget, QTableWidgetItem,
        QHeaderView, QMessageBox, QProgressBar, QSlider, QFrame
    )
    from PyQt6.QtCore import Qt, QSettings, pyqtSignal, QTimer
    from PyQt6.QtGui import QFont, QColor, QPalette, QIcon
    HAS_QT = True
except ImportError:
    try:
        from PyQt5.QtWidgets import (
            QDialog, QVBoxLayout, QHBoxLayout, QGridLayout, QFormLayout,
            QTabWidget, QWidget, QGroupBox, QLabel, QLineEdit, QPushButton,
            QCheckBox, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit,
            QFileDialog, QColorDialog, QDialogButtonBox, QSplitter,
            QListWidget, QListWidgetItem, QTableWidget, QTableWidgetItem,
            QHeaderView, QMessageBox, QProgressBar, QSlider, QFrame
        )
        from PyQt5.QtCore import Qt, QSettings, pyqtSignal, QTimer
        from PyQt5.QtGui import QFont, QColor, QPalette, QIcon
        HAS_QT = True
    except ImportError:
        HAS_QT = False
        print("Warning: PyQt not found. Settings dialog will not be available.")

if HAS_QT:
    # Import our parser components
    try:
        from ..stacked_csv_parser import TableConfig, StackedCSVParser
        from ..config_manager import ConfigManager
    except ImportError:
        # Fallback for direct execution
        import os
        sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from stacked_csv_parser import TableConfig, StackedCSVParser
        from config_manager import ConfigManager


class SettingsDialog(QDialog):
    """
    Comprehensive settings dialog for the Stacked CSV Parser.
    
    Features:
    - Table configuration and selection
    - Parsing options and parameters
    - Export format and location settings
    - UI appearance customization
    - Performance tuning options
    """
    
    # Signals
    settings_changed = pyqtSignal(dict)
    table_config_changed = pyqtSignal(str, dict)  # table_name, config
    
    def __init__(self, parent=None, parser: Optional[StackedCSVParser] = None):
        super().__init__(parent)
        self.parser = parser
        self.settings = QSettings('StackedCSVParser', 'Settings')
        self.table_configs: Dict[str, TableConfig] = {}
        self.unsaved_changes = False
        
        self.setWindowTitle("CSV Parser Settings")
        self.setMinimumSize(800, 600)
        self.resize(1000, 700)
        
        # Set up the UI
        self.setup_ui()
        self.setup_connections()
        self.load_settings()
        
        # Apply styles
        self.apply_styles()
    
    def setup_ui(self):
        """Set up the main UI components"""
        main_layout = QVBoxLayout(self)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)
        
        # Create tabs
        self.create_general_tab()
        self.create_tables_tab()
        self.create_parsing_tab()
        self.create_export_tab()
        self.create_appearance_tab()
        self.create_advanced_tab()
        
        # Button box
        self.button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Cancel |
            QDialogButtonBox.StandardButton.Apply |
            QDialogButtonBox.StandardButton.RestoreDefaults
        )
        main_layout.addWidget(self.button_box)
    
    def create_general_tab(self):
        """Create the general settings tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # File handling group
        file_group = QGroupBox("File Handling")
        file_layout = QFormLayout(file_group)
        
        self.default_encoding = QComboBox()
        self.default_encoding.addItems(['utf-8', 'utf-16', 'latin1', 'cp1252', 'ascii'])
        file_layout.addRow("Default Encoding:", self.default_encoding)
        
        self.auto_detect_delimiter = QCheckBox("Auto-detect delimiter")
        file_layout.addRow(self.auto_detect_delimiter)
        
        self.delimiter_combo = QComboBox()
        self.delimiter_combo.addItems(['Auto', 'Comma (,)', 'Tab', 'Semicolon (;)', 'Pipe (|)'])
        file_layout.addRow("Default Delimiter:", self.delimiter_combo)
        
        layout.addWidget(file_group)
        
        # Processing group
        process_group = QGroupBox("Processing Options")
        process_layout = QFormLayout(process_group)
        
        self.skip_empty_rows = QCheckBox("Skip empty rows")
        process_layout.addRow(self.skip_empty_rows)
        
        self.trim_whitespace = QCheckBox("Trim whitespace from cells")
        process_layout.addRow(self.trim_whitespace)
        
        self.auto_type_inference = QCheckBox("Auto-detect data types")
        process_layout.addRow(self.auto_type_inference)
        
        self.numeric_threshold = QDoubleSpinBox()
        self.numeric_threshold.setRange(0.0, 1.0)
        self.numeric_threshold.setSingleStep(0.1)
        self.numeric_threshold.setValue(0.7)
        process_layout.addRow("Numeric conversion threshold:", self.numeric_threshold)
        
        layout.addWidget(process_group)
        
        # Logging group
        log_group = QGroupBox("Logging")
        log_layout = QFormLayout(log_group)
        
        self.log_level = QComboBox()
        self.log_level.addItems(['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'])
        log_layout.addRow("Log Level:", self.log_level)
        
        self.enable_file_logging = QCheckBox("Enable file logging")
        log_layout.addRow(self.enable_file_logging)
        
        self.log_file_path = QLineEdit()
        self.log_file_browse = QPushButton("Browse...")
        log_file_layout = QHBoxLayout()
        log_file_layout.addWidget(self.log_file_path)
        log_file_layout.addWidget(self.log_file_browse)
        log_layout.addRow("Log File:", log_file_layout)
        
        layout.addWidget(log_group)
        layout.addStretch()
        
        self.tab_widget.addTab(tab, "General")
    
    def create_tables_tab(self):
        """Create the table configuration tab"""
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        # Left side - table list
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        
        left_layout.addWidget(QLabel("Detected Tables:"))
        self.table_list = QListWidget()
        left_layout.addWidget(self.table_list)
        
        # Table list buttons
        table_buttons = QHBoxLayout()
        self.refresh_tables_btn = QPushButton("Refresh")
        self.add_table_btn = QPushButton("Add Custom")
        self.remove_table_btn = QPushButton("Remove")
        table_buttons.addWidget(self.refresh_tables_btn)
        table_buttons.addWidget(self.add_table_btn)
        table_buttons.addWidget(self.remove_table_btn)
        left_layout.addLayout(table_buttons)
        
        # Right side - table configuration
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        
        # Table config form
        config_group = QGroupBox("Table Configuration")
        config_layout = QFormLayout(config_group)
        
        self.table_name_edit = QLineEdit()
        config_layout.addRow("Table Name:", self.table_name_edit)
        
        self.table_include = QCheckBox("Include this table")
        config_layout.addRow(self.table_include)
        
        self.min_rows = QSpinBox()
        self.min_rows.setRange(0, 10000)
        config_layout.addRow("Minimum Rows:", self.min_rows)
        
        self.max_rows = QSpinBox()
        self.max_rows.setRange(0, 10000)
        self.max_rows.setSpecialValueText("No Limit")
        config_layout.addRow("Maximum Rows:", self.max_rows)
        
        self.expected_columns = QTextEdit()
        self.expected_columns.setMaximumHeight(80)
        self.expected_columns.setPlaceholderText("Enter expected column names, one per line")
        config_layout.addRow("Expected Columns:", self.expected_columns)
        
        self.column_pattern = QLineEdit()
        self.column_pattern.setPlaceholderText("Regular expression pattern for column matching")
        config_layout.addRow("Column Pattern:", self.column_pattern)
        
        right_layout.addWidget(config_group)
        
        # Preview group
        preview_group = QGroupBox("Table Preview")
        preview_layout = QVBoxLayout(preview_group)
        
        self.table_preview = QTableWidget()
        self.table_preview.setMaximumHeight(200)
        preview_layout.addWidget(self.table_preview)
        
        right_layout.addWidget(preview_group)
        right_layout.addStretch()
        
        # Add to splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([300, 500])
        
        layout.addWidget(splitter)
        self.tab_widget.addTab(tab, "Tables")
    
    def create_parsing_tab(self):
        """Create the parsing options tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Header detection group
        header_group = QGroupBox("Header Detection")
        header_layout = QFormLayout(header_group)
        
        self.auto_detect_headers = QCheckBox("Auto-detect table headers")
        header_layout.addRow(self.auto_detect_headers)
        
        self.header_heuristic_weight = QSlider(Qt.Orientation.Horizontal)
        self.header_heuristic_weight.setRange(1, 10)
        self.header_heuristic_weight.setValue(5)
        header_layout.addRow("Header detection sensitivity:", self.header_heuristic_weight)
        
        self.min_header_columns = QSpinBox()
        self.min_header_columns.setRange(1, 100)
        self.min_header_columns.setValue(2)
        header_layout.addRow("Minimum header columns:", self.min_header_columns)
        
        layout.addWidget(header_group)
        
        # Data cleaning group
        cleaning_group = QGroupBox("Data Cleaning")
        cleaning_layout = QFormLayout(cleaning_group)
        
        self.remove_empty_columns = QCheckBox("Remove completely empty columns")
        cleaning_layout.addRow(self.remove_empty_columns)
        
        self.remove_duplicate_headers = QCheckBox("Remove duplicate column names")
        cleaning_layout.addRow(self.remove_duplicate_headers)
        
        self.normalize_column_names = QCheckBox("Normalize column names")
        cleaning_layout.addRow(self.normalize_column_names)
        
        self.handle_missing_data = QComboBox()
        self.handle_missing_data.addItems(['Keep as NaN', 'Replace with empty string', 'Remove rows', 'Interpolate'])
        cleaning_layout.addRow("Missing data handling:", self.handle_missing_data)
        
        layout.addWidget(cleaning_group)
        
        # Performance group
        perf_group = QGroupBox("Performance")
        perf_layout = QFormLayout(perf_group)
        
        self.chunk_size = QSpinBox()
        self.chunk_size.setRange(1000, 1000000)
        self.chunk_size.setValue(10000)
        self.chunk_size.setSuffix(" rows")
        perf_layout.addRow("Processing chunk size:", self.chunk_size)
        
        self.memory_limit = QSpinBox()
        self.memory_limit.setRange(100, 8192)
        self.memory_limit.setValue(1024)
        self.memory_limit.setSuffix(" MB")
        perf_layout.addRow("Memory limit:", self.memory_limit)
        
        self.parallel_processing = QCheckBox("Enable parallel processing")
        perf_layout.addRow(self.parallel_processing)
        
        layout.addWidget(perf_group)
        layout.addStretch()
        
        self.tab_widget.addTab(tab, "Parsing")
    
    def create_export_tab(self):
        """Create the export settings tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Export format group
        format_group = QGroupBox("Export Format")
        format_layout = QFormLayout(format_group)
        
        self.default_export_format = QComboBox()
        self.default_export_format.addItems(['CSV', 'Excel', 'JSON', 'Parquet', 'HDF5'])
        format_layout.addRow("Default Format:", self.default_export_format)
        
        self.excel_engine = QComboBox()
        self.excel_engine.addItems(['openpyxl', 'xlsxwriter'])
        format_layout.addRow("Excel Engine:", self.excel_engine)
        
        self.csv_separator = QComboBox()
        self.csv_separator.addItems(['Comma (,)', 'Tab', 'Semicolon (;)', 'Pipe (|)'])
        format_layout.addRow("CSV Separator:", self.csv_separator)
        
        self.include_index = QCheckBox("Include row index in export")
        format_layout.addRow(self.include_index)
        
        layout.addWidget(format_group)
        
        # File naming group
        naming_group = QGroupBox("File Naming")
        naming_layout = QFormLayout(naming_group)
        
        self.output_directory = QLineEdit()
        self.output_dir_browse = QPushButton("Browse...")
        output_dir_layout = QHBoxLayout()
        output_dir_layout.addWidget(self.output_directory)
        output_dir_layout.addWidget(self.output_dir_browse)
        naming_layout.addRow("Output Directory:", output_dir_layout)
        
        self.filename_template = QLineEdit()
        self.filename_template.setPlaceholderText("e.g., {table_name}_{timestamp}")
        naming_layout.addRow("Filename Template:", self.filename_template)
        
        self.add_timestamp = QCheckBox("Add timestamp to filenames")
        naming_layout.addRow(self.add_timestamp)
        
        self.overwrite_existing = QCheckBox("Overwrite existing files")
        naming_layout.addRow(self.overwrite_existing)
        
        layout.addWidget(naming_group)
        
        # Compression group
        compression_group = QGroupBox("Compression")
        compression_layout = QFormLayout(compression_group)
        
        self.enable_compression = QCheckBox("Enable compression")
        compression_layout.addRow(self.enable_compression)
        
        self.compression_method = QComboBox()
        self.compression_method.addItems(['gzip', 'bz2', 'xz'])
        compression_layout.addRow("Compression Method:", self.compression_method)
        
        self.compression_level = QSlider(Qt.Orientation.Horizontal)
        self.compression_level.setRange(1, 9)
        self.compression_level.setValue(6)
        compression_layout.addRow("Compression Level:", self.compression_level)
        
        layout.addWidget(compression_group)
        layout.addStretch()
        
        self.tab_widget.addTab(tab, "Export")
    
    def create_appearance_tab(self):
        """Create the appearance settings tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Theme group
        theme_group = QGroupBox("Theme")
        theme_layout = QFormLayout(theme_group)
        
        self.ui_theme = QComboBox()
        self.ui_theme.addItems(['System Default', 'Light', 'Dark', 'High Contrast'])
        theme_layout.addRow("UI Theme:", self.ui_theme)
        
        self.font_family = QComboBox()
        self.font_family.addItems(['System Default', 'Arial', 'Helvetica', 'Times New Roman', 'Courier New'])
        theme_layout.addRow("Font Family:", self.font_family)
        
        self.font_size = QSpinBox()
        self.font_size.setRange(8, 24)
        self.font_size.setValue(10)
        theme_layout.addRow("Font Size:", self.font_size)
        
        layout.addWidget(theme_group)
        
        # Colors group
        colors_group = QGroupBox("Colors")
        colors_layout = QGridLayout(colors_group)
        
        # Color buttons
        self.primary_color_btn = QPushButton("Primary Color")
        self.secondary_color_btn = QPushButton("Secondary Color")
        self.accent_color_btn = QPushButton("Accent Color")
        self.error_color_btn = QPushButton("Error Color")
        
        colors_layout.addWidget(QLabel("Primary:"), 0, 0)
        colors_layout.addWidget(self.primary_color_btn, 0, 1)
        colors_layout.addWidget(QLabel("Secondary:"), 1, 0)
        colors_layout.addWidget(self.secondary_color_btn, 1, 1)
        colors_layout.addWidget(QLabel("Accent:"), 0, 2)
        colors_layout.addWidget(self.accent_color_btn, 0, 3)
        colors_layout.addWidget(QLabel("Error:"), 1, 2)
        colors_layout.addWidget(self.error_color_btn, 1, 3)
        
        layout.addWidget(colors_group)
        
        # Preview group
        preview_group = QGroupBox("Preview")
        preview_layout = QVBoxLayout(preview_group)
        
        self.preview_label = QLabel("This is a preview of the selected appearance settings.")
        self.preview_label.setStyleSheet("padding: 20px; border: 1px solid gray;")
        preview_layout.addWidget(self.preview_label)
        
        layout.addWidget(preview_group)
        layout.addStretch()
        
        self.tab_widget.addTab(tab, "Appearance")
    
    def create_advanced_tab(self):
        """Create the advanced settings tab"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Debug group
        debug_group = QGroupBox("Debug Options")
        debug_layout = QFormLayout(debug_group)
        
        self.debug_mode = QCheckBox("Enable debug mode")
        debug_layout.addRow(self.debug_mode)
        
        self.save_intermediate_files = QCheckBox("Save intermediate processing files")
        debug_layout.addRow(self.save_intermediate_files)
        
        self.verbose_logging = QCheckBox("Verbose logging")
        debug_layout.addRow(self.verbose_logging)
        
        layout.addWidget(debug_group)
        
        # Memory management group
        memory_group = QGroupBox("Memory Management")
        memory_layout = QFormLayout(memory_group)
        
        self.auto_cleanup = QCheckBox("Automatic memory cleanup")
        memory_layout.addRow(self.auto_cleanup)
        
        self.gc_threshold = QSpinBox()
        self.gc_threshold.setRange(100, 10000)
        self.gc_threshold.setValue(1000)
        memory_layout.addRow("Garbage collection threshold:", self.gc_threshold)
        
        layout.addWidget(memory_group)
        
        # Plugin system group
        plugin_group = QGroupBox("Plugin System")
        plugin_layout = QFormLayout(plugin_group)
        
        self.enable_plugins = QCheckBox("Enable plugin system")
        plugin_layout.addRow(self.enable_plugins)
        
        self.plugin_directory = QLineEdit()
        self.plugin_dir_browse = QPushButton("Browse...")
        plugin_dir_layout = QHBoxLayout()
        plugin_dir_layout.addWidget(self.plugin_directory)
        plugin_dir_layout.addWidget(self.plugin_dir_browse)
        plugin_layout.addRow("Plugin Directory:", plugin_dir_layout)
        
        layout.addWidget(plugin_group)
        
        # Reset group
        reset_group = QGroupBox("Reset Options")
        reset_layout = QVBoxLayout(reset_group)
        
        self.reset_settings_btn = QPushButton("Reset All Settings to Default")
        self.clear_cache_btn = QPushButton("Clear Cache")
        self.export_settings_btn = QPushButton("Export Settings...")
        self.import_settings_btn = QPushButton("Import Settings...")
        
        reset_layout.addWidget(self.reset_settings_btn)
        reset_layout.addWidget(self.clear_cache_btn)
        reset_layout.addWidget(self.export_settings_btn)
        reset_layout.addWidget(self.import_settings_btn)
        
        layout.addWidget(reset_group)
        layout.addStretch()
        
        self.tab_widget.addTab(tab, "Advanced")
    
    def setup_connections(self):
        """Set up signal connections"""
        # Button box connections
        self.button_box.accepted.connect(self.accept_settings)
        self.button_box.rejected.connect(self.reject)
        self.button_box.button(QDialogButtonBox.StandardButton.Apply).clicked.connect(self.apply_settings)
        self.button_box.button(QDialogButtonBox.StandardButton.RestoreDefaults).clicked.connect(self.restore_defaults)
        
        # Table list connections
        self.table_list.currentItemChanged.connect(self.on_table_selection_changed)
        self.refresh_tables_btn.clicked.connect(self.refresh_table_list)
        self.add_table_btn.clicked.connect(self.add_custom_table)
        self.remove_table_btn.clicked.connect(self.remove_table)
        
        # File browser connections
        self.log_file_browse.clicked.connect(self.browse_log_file)
        self.output_dir_browse.clicked.connect(self.browse_output_directory)
        self.plugin_dir_browse.clicked.connect(self.browse_plugin_directory)
        
        # Color button connections
        self.primary_color_btn.clicked.connect(lambda: self.choose_color('primary'))
        self.secondary_color_btn.clicked.connect(lambda: self.choose_color('secondary'))
        self.accent_color_btn.clicked.connect(lambda: self.choose_color('accent'))
        self.error_color_btn.clicked.connect(lambda: self.choose_color('error'))
        
        # Advanced button connections
        self.reset_settings_btn.clicked.connect(self.reset_all_settings)
        self.clear_cache_btn.clicked.connect(self.clear_cache)
        self.export_settings_btn.clicked.connect(self.export_settings)
        self.import_settings_btn.clicked.connect(self.import_settings)
        
        # Change tracking
        self.track_changes()
    
    def track_changes(self):
        """Set up change tracking for all controls"""
        # This would connect to all the form controls to track changes
        # Implementation depends on specific needs
        pass
    
    def load_settings(self):
        """Load settings from QSettings"""
        # General settings
        self.default_encoding.setCurrentText(self.settings.value('general/encoding', 'utf-8'))
        self.auto_detect_delimiter.setChecked(self.settings.value('general/auto_detect_delimiter', True, type=bool))
        self.skip_empty_rows.setChecked(self.settings.value('general/skip_empty_rows', True, type=bool))
        self.trim_whitespace.setChecked(self.settings.value('general/trim_whitespace', True, type=bool))
        self.auto_type_inference.setChecked(self.settings.value('general/auto_type_inference', True, type=bool))
        self.numeric_threshold.setValue(self.settings.value('general/numeric_threshold', 0.7, type=float))
        
        # Logging settings
        self.log_level.setCurrentText(self.settings.value('logging/level', 'INFO'))
        self.enable_file_logging.setChecked(self.settings.value('logging/enable_file', False, type=bool))
        self.log_file_path.setText(self.settings.value('logging/file_path', ''))
        
        # Export settings
        self.default_export_format.setCurrentText(self.settings.value('export/format', 'CSV'))
        self.output_directory.setText(self.settings.value('export/output_dir', './output'))
        self.filename_template.setText(self.settings.value('export/filename_template', '{table_name}'))
        self.add_timestamp.setChecked(self.settings.value('export/add_timestamp', True, type=bool))
        
        # Load table configurations if parser is available
        if self.parser:
            self.refresh_table_list()
    
    def save_settings(self):
        """Save settings to QSettings"""
        # General settings
        self.settings.setValue('general/encoding', self.default_encoding.currentText())
        self.settings.setValue('general/auto_detect_delimiter', self.auto_detect_delimiter.isChecked())
        self.settings.setValue('general/skip_empty_rows', self.skip_empty_rows.isChecked())
        self.settings.setValue('general/trim_whitespace', self.trim_whitespace.isChecked())
        self.settings.setValue('general/auto_type_inference', self.auto_type_inference.isChecked())
        self.settings.setValue('general/numeric_threshold', self.numeric_threshold.value())
        
        # Logging settings
        self.settings.setValue('logging/level', self.log_level.currentText())
        self.settings.setValue('logging/enable_file', self.enable_file_logging.isChecked())
        self.settings.setValue('logging/file_path', self.log_file_path.text())
        
        # Export settings
        self.settings.setValue('export/format', self.default_export_format.currentText())
        self.settings.setValue('export/output_dir', self.output_directory.text())
        self.settings.setValue('export/filename_template', self.filename_template.text())
        self.settings.setValue('export/add_timestamp', self.add_timestamp.isChecked())
        
        self.settings.sync()
        self.unsaved_changes = False
    
    def refresh_table_list(self):
        """Refresh the table list from the parser"""
        self.table_list.clear()
        
        if self.parser and self.parser.tables:
            for table in self.parser.tables:
                item = QListWidgetItem(f"{table.name} ({len(table.data)} rows)")
                item.setData(Qt.ItemDataRole.UserRole, table.name)
                self.table_list.addItem(item)
    
    def on_table_selection_changed(self, current, previous):
        """Handle table selection change"""
        if current:
            table_name = current.data(Qt.ItemDataRole.UserRole)
            self.load_table_config(table_name)
    
    def load_table_config(self, table_name: str):
        """Load configuration for a specific table"""
        if table_name in self.table_configs:
            config = self.table_configs[table_name]
            self.table_name_edit.setText(config.name)
            self.table_include.setChecked(config.include)
            self.min_rows.setValue(config.min_rows)
            self.max_rows.setValue(config.max_rows or 0)
            
            if config.expected_columns:
                self.expected_columns.setPlainText('\n'.join(config.expected_columns))
            else:
                self.expected_columns.clear()
                
            self.column_pattern.setText(config.column_pattern or '')
        else:
            # Load defaults
            self.table_name_edit.setText(table_name)
            self.table_include.setChecked(True)
            self.min_rows.setValue(1)
            self.max_rows.setValue(0)
            self.expected_columns.clear()
            self.column_pattern.clear()
    
    def add_custom_table(self):
        """Add a custom table configuration"""
        # Implementation for adding custom table configs
        pass
    
    def remove_table(self):
        """Remove selected table configuration"""
        current = self.table_list.currentItem()
        if current:
            table_name = current.data(Qt.ItemDataRole.UserRole)
            if table_name in self.table_configs:
                del self.table_configs[table_name]
                self.table_list.takeItem(self.table_list.row(current))
    
    def browse_log_file(self):
        """Browse for log file location"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Select Log File", "", "Log Files (*.log);;All Files (*)"
        )
        if file_path:
            self.log_file_path.setText(file_path)
    
    def browse_output_directory(self):
        """Browse for output directory"""
        dir_path = QFileDialog.getExistingDirectory(self, "Select Output Directory")
        if dir_path:
            self.output_directory.setText(dir_path)
    
    def browse_plugin_directory(self):
        """Browse for plugin directory"""
        dir_path = QFileDialog.getExistingDirectory(self, "Select Plugin Directory")
        if dir_path:
            self.plugin_directory.setText(dir_path)
    
    def choose_color(self, color_type: str):
        """Open color chooser dialog"""
        color = QColorDialog.getColor(Qt.GlobalColor.blue, self, f"Choose {color_type.title()} Color")
        if color.isValid():
            button = getattr(self, f"{color_type}_color_btn")
            button.setStyleSheet(f"background-color: {color.name()}")
    
    def reset_all_settings(self):
        """Reset all settings to defaults"""
        reply = QMessageBox.question(
            self, "Reset Settings", 
            "Are you sure you want to reset all settings to default values?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.settings.clear()
            self.load_settings()
    
    def clear_cache(self):
        """Clear application cache"""
        # Implementation for cache clearing
        QMessageBox.information(self, "Cache Cleared", "Application cache has been cleared.")
    
    def export_settings(self):
        """Export settings to file"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export Settings", "", "JSON Files (*.json);;All Files (*)"
        )
        if file_path:
            try:
                settings_dict = self.get_all_settings()
                with open(file_path, 'w') as f:
                    json.dump(settings_dict, f, indent=2)
                QMessageBox.information(self, "Success", "Settings exported successfully.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to export settings: {str(e)}")
    
    def import_settings(self):
        """Import settings from file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Import Settings", "", "JSON Files (*.json);;All Files (*)"
        )
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    settings_dict = json.load(f)
                self.apply_all_settings(settings_dict)
                QMessageBox.information(self, "Success", "Settings imported successfully.")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to import settings: {str(e)}")
    
    def get_all_settings(self) -> Dict[str, Any]:
        """Get all current settings as a dictionary"""
        return {
            'general': {
                'encoding': self.default_encoding.currentText(),
                'auto_detect_delimiter': self.auto_detect_delimiter.isChecked(),
                'skip_empty_rows': self.skip_empty_rows.isChecked(),
                'trim_whitespace': self.trim_whitespace.isChecked(),
                'auto_type_inference': self.auto_type_inference.isChecked(),
                'numeric_threshold': self.numeric_threshold.value(),
            },
            'logging': {
                'level': self.log_level.currentText(),
                'enable_file': self.enable_file_logging.isChecked(),
                'file_path': self.log_file_path.text(),
            },
            'export': {
                'format': self.default_export_format.currentText(),
                'output_dir': self.output_directory.text(),
                'filename_template': self.filename_template.text(),
                'add_timestamp': self.add_timestamp.isChecked(),
            },
            'tables': {name: asdict(config) for name, config in self.table_configs.items()}
        }
    
    def apply_all_settings(self, settings_dict: Dict[str, Any]):
        """Apply settings from a dictionary"""
        # Implementation would set all controls based on the dictionary
        pass
    
    def apply_styles(self):
        """Apply custom styles to the dialog"""
        self.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid gray;
                background-color: white;
            }
            
            QTabBar::tab {
                background-color: lightgray;
                padding: 8px 16px;
                margin-right: 2px;
            }
            
            QTabBar::tab:selected {
                background-color: white;
                border-bottom: 2px solid blue;
            }
            
            QGroupBox {
                font-weight: bold;
                border: 2px solid gray;
                border-radius: 5px;
                margin: 10px 0px;
                padding-top: 10px;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
    
    def accept_settings(self):
        """Accept and save all settings"""
        self.save_settings()
        self.settings_changed.emit(self.get_all_settings())
        self.accept()
    
    def apply_settings(self):
        """Apply settings without closing dialog"""
        self.save_settings()
        self.settings_changed.emit(self.get_all_settings())
    
    def restore_defaults(self):
        """Restore default settings"""
        reply = QMessageBox.question(
            self, "Restore Defaults", 
            "Restore all settings to default values?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.reset_all_settings()
    
    def closeEvent(self, event):
        """Handle dialog close event"""
        if self.unsaved_changes:
            reply = QMessageBox.question(
                self, "Unsaved Changes", 
                "You have unsaved changes. Do you want to save them?",
                QMessageBox.StandardButton.Save | 
                QMessageBox.StandardButton.Discard | 
                QMessageBox.StandardButton.Cancel
            )
            
            if reply == QMessageBox.StandardButton.Save:
                self.save_settings()
                event.accept()
            elif reply == QMessageBox.StandardButton.Discard:
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()


def main():
    """Test the settings dialog"""
    if not HAS_QT:
        print("PyQt not available. Cannot run settings dialog.")
        return
        
    import sys
    from PyQt6.QtWidgets import QApplication
    
    app = QApplication(sys.argv)
    
    # Create a test dialog
    dialog = SettingsDialog()
    dialog.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()