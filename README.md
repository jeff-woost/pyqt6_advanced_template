# PyQt6 Comprehensive GUI Template

A complete, feature-rich PyQt6 GUI template demonstrating all major widgets, layouts, and capabilities of the PyQt6 framework. This template serves as both a learning resource and a starting point for building professional desktop applications.

## 🚀 Features

### Comprehensive Widget Showcase
- **Basic Widgets**: Labels, buttons, input fields, sliders, progress bars
- **Layout Management**: Box layouts, grid layouts, form layouts, splitters
- **Input Widgets**: Text editors, date/time pickers, combo boxes, spin boxes
- **Display Widgets**: Tables, trees, lists, text browsers, LCD displays
- **Container Widgets**: Group boxes, tabs, scroll areas, stacked widgets
- **Advanced Widgets**: Model/view architecture, undo framework, file system models
- **Graphics & Painting**: Custom painting, animations, charts, gradients
- **Data Visualization**: Bar charts, line charts, pie charts, area charts
- **Custom Widgets**: Building custom widget components from scratch
- **Dialog Widgets**: Color picker, font selector, input dialogs, message boxes

### Professional Application Structure
- **Theme Management**: Light/dark themes with custom stylesheets
- **Settings Persistence**: Automatic saving/loading of user preferences
- **Dockable Panels**: Property panel, log viewer, toolbox
- **Menu System**: Complete menu hierarchy with actions
- **Toolbars**: Customizable toolbars with actions
- **Status Bar**: Status panels with system information

## 📋 Requirements

- Python 3.8+
- PyQt6 6.0.0+

```bash
# Install dependencies
pip install PyQt6 PyQt6-Charts
```

## 🚀 Quick Start

1. Clone the repository:
```bash
git clone https://github.com/yourusername/pyqt6-gui-template.git
cd pyqt6-gui-template
```

2. Run the application:
```bash
python main.py
```

## 📁 Project Structure

```
pyqt6-gui-template/
│
├── main.py                    # Application entry point
├── README.md                  # Project documentation
├── PYQT6_CLASS_STRUCTURE.md   # Class and function documentation
│
├── src/                       # Source code
│   ├── main_window.py         # Main application window
│   │
│   ├── tabs/                  # Tab demonstration modules
│   │   ├── basic_widgets_tab.py
│   │   ├── layout_demo_tab.py
│   │   ├── input_widgets_tab.py
│   │   ├── display_widgets_tab.py
│   │   ├── container_widgets_tab.py
│   │   ├── advanced_widgets_tab.py
│   │   ├── graphics_tab.py
│   │   ├── data_visualization_tab.py
│   │   └── custom_widgets_tab.py
│   │
│   ├── dialogs/               # Dialog windows
│   │   ├── about_dialog.py
│   │   ├── settings_dialog.py
│   │   └── demo_dialogs.py
│   │
│   ├── widgets/               # Custom widgets
│   │   ├── status_widgets.py
│   │   └── dock_widgets.py
│   │
│   └── utils/                 # Utility modules
│       ├── theme_manager.py
│       └── settings_manager.py
│
└── assets/                    # Application assets
    ├── icons/
    └── images/
```

## 🎯 Usage

The template is organized into tabs, each showcasing different aspects of PyQt6:

- **Basic Widgets**: Simple widgets like buttons, labels, and checkboxes
- **Layouts**: Different layout systems (box, grid, form, etc.)
- **Input Widgets**: Various ways to collect user input
- **Display Widgets**: Widgets for displaying information
- **Containers**: Group boxes, tabs, and other container widgets
- **Advanced**: Model/view architecture and undo framework
- **Graphics**: Custom painting and animations
- **Data Visualization**: Charts and plots
- **Custom Widgets**: Building custom widget components

## 🔧 Customization

To use this template for your own application:

1. Start by modifying `main.py` and `src/main_window.py` to match your needs
2. Remove demonstration tabs you don't need
3. Add your own functionality by creating new modules
4. Customize the theme in `src/utils/theme_manager.py`

## 📘 Documentation

For detailed documentation of all classes and functions, see [PYQT6_CLASS_STRUCTURE.md](PYQT6_CLASS_STRUCTURE.md).

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- The Qt Company for the Qt framework
- Riverbank Computing for PyQt6
- Python Software Foundation for Python
- The open-source community for inspiration