# PyQt6 Comprehensive GUI Template - Class Structure Documentation

This document provides a complete overview of all classes, methods, and their purposes in the PyQt6 GUI Template project. It serves as a reference guide for understanding the structure and functionality of each component.

## Table of Contents

1. [Main Application](#1-main-application)
2. [Main Window](#2-main-window)
3. [Basic Widgets Tab](#3-basic-widgets-tab)
4. [Layout Demo Tab](#4-layout-demo-tab)
5. [Input Widgets Tab](#5-input-widgets-tab)
6. [Display Widgets Tab](#6-display-widgets-tab)
7. [Container Widgets Tab](#7-container-widgets-tab)
8. [Advanced Widgets Tab](#8-advanced-widgets-tab)
9. [Graphics Tab](#9-graphics-tab)
10. [Data Visualization Tab](#10-data-visualization-tab)
11. [Custom Widgets Tab](#11-custom-widgets-tab)
12. [Dialog Demonstrations](#12-dialog-demonstrations)
13. [Status and Dock Widgets](#13-status-and-dock-widgets)
14. [Dialogs](#14-dialogs)
15. [Utility Classes](#15-utility-classes)

## 1. Main Application

### `main.py`

**TemplateApplication** - Main application controller
- `__init__()` - Initialize application
- `initialize()` - Set up application components
- `load_application_settings()` - Restore saved settings
- `save_application_settings()` - Save application state
- `run()` - Run the application
- `shutdown()` - Perform cleanup on exit

## 2. Main Window

### `src/main_window.py`

**MainWindow** - Main application window
- `__init__(settings_manager)` - Initialize with settings manager
- `init_ui()` - Set up user interface components
- `add_demo_tabs()` - Add all demonstration tabs
- `setup_menus()` - Create application menu bar
- `setup_toolbars()` - Create application toolbars
- `setup_statusbar()` - Create status bar
- `setup_docks()` - Create dock widgets
- `setup_connections()` - Connect signal handlers
- `setup_timers()` - Set up application timers
- `change_theme(theme_name)` - Change application theme
- `toggle_fullscreen()` - Toggle full screen mode
- `show_settings()` - Show settings dialog
- `show_about()` - Show about dialog
- `update_status()` - Update status information
- `closeEvent(event)` - Handle window close

## 3. Basic Widgets Tab

### `src/tabs/basic_widgets_tab.py`

**BasicWidgetsTab** - Demonstrates fundamental widgets
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `create_left_column()` - Create labels and buttons section
- `create_middle_column()` - Create input widgets section
- `create_right_column()` - Create selection widgets section
- `setup_connections()` - Connect widget signals
- `on_text_changed(text)` - Handle text changes
- `on_combo_changed(text)` - Handle combo box selection
- `on_list_changed(text)` - Handle list selection

## 4. Layout Demo Tab

### `src/tabs/layout_demo_tab.py`

**LayoutDemoTab** - Demonstrates layout managers
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `create_box_layouts()` - Demonstrate VBox and HBox layouts
- `create_grid_layout()` - Demonstrate grid layout
- `create_form_layout()` - Demonstrate form layout
- `create_stacked_layout()` - Demonstrate stacked layout
- `create_page(title, content)` - Create a page for stacked layout
- `create_splitter_layout()` - Demonstrate splitter layout

## 5. Input Widgets Tab

### `src/tabs/input_widgets_tab.py`

**InputWidgetsTab** - Demonstrates input widgets
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `create_text_inputs()` - Show text input widgets
- `create_numeric_inputs()` - Show numeric input widgets
- `create_datetime_inputs()` - Show date/time inputs
- `create_selection_inputs()` - Show selection widgets
- `setup_connections()` - Connect widget signals
- `on_text_changed(text)` - Handle text changes
- `on_date_selected()` - Handle date selection

## 6. Display Widgets Tab

### `src/tabs/display_widgets_tab.py`

**DisplayWidgetsTab** - Demonstrates display widgets
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `create_text_displays()` - Show text display widgets
- `create_data_displays()` - Show data display widgets
- `create_indicators()` - Show progress and indicators
- `setup_timers()` - Set up animation timers
- `update_progress()` - Update progress bar animations
- `update_lcd()` - Update LCD display
- `reload_text_content()` - Reload browser content
- `add_table_row()` - Add row to table widget
- `remove_table_row()` - Remove selected table row
- `clear_table()` - Clear all table contents
- `add_list_item()` - Add item to list widget
- `remove_list_item()` - Remove selected list item
- `check_all_items()` - Check all list items

## 7. Container Widgets Tab

### `src/tabs/container_widgets_tab.py`

**ContainerWidgetsTab** - Demonstrates container widgets
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `create_grouping_widgets()` - Show grouping containers
- `create_stacked_widgets()` - Show stacked containers
- `create_scroll_widgets()` - Show scrolling containers
- `create_advanced_containers()` - Show advanced containers
- `close_tab(index)` - Close tab at given index
- `add_new_tab(tab_widget)` - Add a new tab dynamically
- `switch_page(index, buttons)` - Switch stacked widget page
- `toggle_auto_cycle(enabled)` - Toggle automatic page cycling
- `cycle_pages()` - Cycle through stacked pages

## 8. Advanced Widgets Tab

### `src/tabs/advanced_widgets_tab.py`

**SimpleCommand** - Undo command for text changes
- `__init__(text_edit, old_text, new_text)` - Initialize command
- `undo()` - Restore previous text
- `redo()` - Apply new text

**ColorCommand** - Undo command for color changes
- `__init__(label, old_color, new_color)` - Initialize command
- `undo()` - Restore previous color
- `redo()` - Apply new color

**SetupWizardPage1** - First wizard page
- `__init__(parent)` - Initialize page

**SetupWizardPage2** - Second wizard page
- `__init__(parent)` - Initialize page

**SetupWizardPage3** - Third wizard page
- `__init__(parent)` - Initialize page

**SetupWizardPage4** - Fourth wizard page
- `__init__(parent)` - Initialize page
- `initializePage()` - Set up page when shown

**AdvancedWidgetsTab** - Demonstrates advanced widgets
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `create_model_view_widgets()` - Show model/view widgets
- `create_dialog_widgets()` - Show dialog demonstrations
- `create_undo_widgets()` - Show undo framework
- `create_wizard_demo()` - Show wizard demonstration
- `sync_views(current, views)` - Sync file system views
- `add_model_row()` - Add row to model
- `remove_model_row(view)` - Remove row from model
- `check_all_model_items()` - Check all model items
- `show_color_dialog()` - Display color dialog
- `show_font_dialog()` - Display font dialog
- `show_text_input()` - Display text input dialog
- `show_int_input()` - Display integer input dialog
- `show_double_input()` - Display double input dialog
- `show_item_input()` - Display item selection dialog
- `show_info_message()` - Show information message
- `show_warning_message()` - Show warning message
- `show_error_message()` - Show error message
- `show_question_message()` - Show question message
- `show_progress_dialog()` - Show progress dialog
- `show_multiple_progress()` - Show multiple progress operations
- `make_text_change()` - Make text change for undo demo
- `make_color_change()` - Change color with undo support
- `make_random_color_change()` - Apply random color
- `update_stack_info(index)` - Update undo stack info
- `launch_wizard()` - Launch setup wizard

## 9. Graphics Tab

### `src/tabs/graphics_tab.py`

**PaintingWidget** - Custom painting widget
- `__init__()` - Initialize widget
- `set_demo_type(demo_type)` - Set demonstration type
- `animate()` - Perform animation step
- `paintEvent(event)` - Handle paint event
- `draw_shapes(painter)` - Draw basic shapes
- `draw_gradients(painter)` - Draw gradient examples
- `draw_paths(painter)` - Draw path examples
- `draw_animation(painter)` - Draw animated graphics

**GraphicsTab** - Demonstrates graphics capabilities
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `change_demo_type(demo_type)` - Change graphics demo
- `toggle_animation(enabled)` - Toggle animation
- `change_animation_speed(speed)` - Change animation speed

## 10. Data Visualization Tab

### `src/tabs/data_visualization_tab.py`

**ChartWidget** - Custom chart widget
- `__init__(chart_type)` - Initialize widget
- `set_chart_type(chart_type)` - Set chart type
- `set_data(data)` - Update chart data
- `paintEvent(event)` - Handle paint event
- `draw_bar_chart(painter)` - Draw bar chart
- `draw_line_chart(painter)` - Draw line chart
- `draw_pie_chart(painter)` - Draw pie chart
- `draw_area_chart(painter)` - Draw area chart

**DataVisualizationTab** - Demonstrates data visualization
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `setup_timer()` - Set up animation timer
- `change_chart_type(chart_type)` - Change chart type
- `toggle_animation(enabled)` - Toggle data animation
- `animate_data()` - Animate chart data
- `randomize_data()` - Randomize chart data
- `update_data_table()` - Update data table

## 11. Custom Widgets Tab

### `src/tabs/custom_widgets_tab.py`

**DigitalClock** - Custom digital clock widget
- `__init__()` - Initialize widget
- `paintEvent(event)` - Draw clock

**CircularProgressBar** - Custom circular progress bar
- `__init__()` - Initialize widget
- `set_value(value)` - Set progress value
- `paintEvent(event)` - Draw progress bar

**AnimatedButton** - Button with hover animation
- `__init__(text)` - Initialize button
- `enterEvent(event)` - Handle mouse enter
- `leaveEvent(event)` - Handle mouse leave
- `start_animation()` - Start hover animation
- `stop_animation()` - Stop animation
- `animate_step()` - Update animation
- `paintEvent(event)` - Draw button

**ColorPicker** - Simple color picker widget
- `__init__()` - Initialize widget
- `paintEvent(event)` - Draw color picker
- `mousePressEvent(event)` - Handle mouse click

**CustomWidgetsTab** - Demonstrates custom widgets
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `create_display_widgets()` - Show custom displays
- `create_input_widgets()` - Show custom inputs
- `create_animation_widgets()` - Show custom animations
- `on_color_changed(color)` - Handle color change

## 12. Dialog Demonstrations

### `src/dialogs/demo_dialogs.py`

**DemoDialogsTab** - Demonstrates various dialog types
- `__init__()` - Initialize tab
- `init_ui()` - Set up user interface
- `show_info()` - Show information dialog
- `show_warning()` - Show warning dialog
- `show_error()` - Show error dialog
- `show_question()` - Show question dialog
- `get_text()` - Show text input dialog
- `get_int()` - Show integer input dialog
- `get_double()` - Show double input dialog
- `get_item()` - Show item selection dialog
- `open_file()` - Show open file dialog
- `save_file()` - Show save file dialog
- `select_directory()` - Show directory selection dialog
- `select_color()` - Show color selection dialog
- `select_font()` - Show font selection dialog
- `show_progress()` - Show progress dialog

## 13. Status and Dock Widgets

### `src/widgets/status_widgets.py`

**StatusPanel** - Status bar panel widget
- `__init__()` - Initialize widget
- `init_ui()` - Set up user interface
- `setup_timer()` - Set up update timer
- `update_status()` - Update status information

### `src/widgets/dock_widgets.py`

**PropertyDock** - Property panel widget
- `__init__()` - Initialize widget
- `init_ui()` - Set up user interface
- `add_sample_properties()` - Add sample property data

**LogDock** - Log panel widget
- `__init__()` - Initialize widget
- `init_ui()` - Set up user interface
- `add_sample_logs()` - Add sample log entries
- `clear_log()` - Clear log contents
- `save_log()` - Save log to file

**ToolboxDock** - Toolbox panel widget
- `__init__()` - Initialize widget
- `init_ui()` - Set up user interface
- `select_tool(tool_name)` - Handle tool selection

## 14. Dialogs

### `src/dialogs/settings_dialog.py`

**SettingsDialog** - Application settings dialog
- `__init__(controller, parent)` - Initialize dialog
- `init_ui()` - Set up user interface
- `create_general_tab()` - Create general settings tab
- `create_feed_tab()` - Create feed settings tab
- `create_display_tab()` - Create display settings tab
- `create_notification_tab()` - Create notification settings tab
- `load_settings()` - Load current settings
- `apply_settings()` - Apply without closing
- `save_settings()` - Save settings
- `accept()` - Accept and save settings

### `src/dialogs/about_dialog.py`

**AboutDialog** - About dialog
- `__init__(parent)` - Initialize dialog
- `init_ui()` - Set up user interface
- `create_about_tab()` - Create about tab
- `create_system_tab()` - Create system info tab
- `create_credits_tab()` - Create credits tab

## 15. Utility Classes

### `src/utils/theme_manager.py`

**ThemeManager** - Handles application theming
- `apply_theme(app, theme_name)` - Apply theme to application
- `apply_dark_theme(app)` - Apply dark theme
- `apply_light_theme(app)` - Apply light theme
- `apply_auto_theme(app)` - Apply system theme
- `get_dark_stylesheet()` - Get dark theme CSS
- `get_light_stylesheet()` - Get light theme CSS

### `src/utils/settings_manager.py`

**SettingsManager** - Manages application settings
- `__init__()` - Initialize manager
- `get_setting(key, default)` - Get setting value
- `set_setting(key, value)` - Set setting value
- `remove_setting(key)` - Remove setting
- `has_setting(key)` - Check if setting exists
- `get_all_settings()` - Get all settings as dict
- `clear_all_settings()` - Clear all settings
- `sync()` - Sync settings to storage