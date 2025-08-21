"""
Custom Widgets Tab
Demonstrates custom widget creation
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QTabWidget, QGroupBox, QPushButton, QLabel,
    QSlider, QSpinBox, QComboBox, QCheckBox,
    QProgressBar, QFrame
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush, QFont, QLinearGradient
import math

class DigitalClock(QWidget):
    """Custom digital clock widget"""
    
    def __init__(self):
        super().__init__()
        self.setMinimumSize(200, 60)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(1000)
        
    def paintEvent(self, event):
        """Paint the digital clock"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Background
        painter.fillRect(self.rect(), QColor(20, 20, 20))
        
        # Get current time
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        
        # Draw time
        painter.setPen(QPen(QColor(0, 255, 0)))
        painter.setFont(QFont("Courier", 20, QFont.Weight.Bold))
        painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, current_time)

class CircularProgressBar(QWidget):
    """Custom circular progress bar"""
    
    def __init__(self):
        super().__init__()
        self.value = 0
        self.setMinimumSize(100, 100)
        
    def set_value(self, value):
        """Set progress value (0-100)"""
        self.value = max(0, min(100, value))
        self.update()
        
    def paintEvent(self, event):
        """Paint the circular progress bar"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        width = self.width()
        height = self.height()
        size = min(width, height) - 20
        
        # Center
        center_x = width // 2
        center_y = height // 2
        
        # Background circle
        painter.setPen(QPen(QColor(100, 100, 100), 8))
        painter.drawEllipse(center_x - size//2, center_y - size//2, size, size)
        
        # Progress arc
        painter.setPen(QPen(QColor(0, 150, 255), 8))
        start_angle = 90 * 16  # Start at top
        span_angle = -(self.value * 360 // 100) * 16  # Clockwise
        painter.drawArc(center_x - size//2, center_y - size//2, size, size, start_angle, span_angle)
        
        # Center text
        painter.setPen(QPen(QColor(255, 255, 255)))
        painter.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, f"{self.value}%")

class AnimatedButton(QPushButton):
    """Custom animated button"""
    
    def __init__(self, text=""):
        super().__init__(text)
        self.animation_value = 0
        self.is_animating = False
        
        # Animation timer
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.animate_step)
        
    def enterEvent(self, event):
        """Mouse enter event"""
        super().enterEvent(event)
        if not self.is_animating:
            self.start_animation()
            
    def leaveEvent(self, event):
        """Mouse leave event"""
        super().leaveEvent(event)
        self.stop_animation()
        
    def start_animation(self):
        """Start hover animation"""
        self.is_animating = True
        self.animation_timer.start(50)
        
    def stop_animation(self):
        """Stop hover animation"""
        self.is_animating = False
        self.animation_timer.stop()
        self.animation_value = 0
        self.update()
        
    def animate_step(self):
        """Animation step"""
        self.animation_value += 10
        if self.animation_value > 360:
            self.animation_value = 0
        self.update()
        
    def paintEvent(self, event):
        """Custom paint event"""
        super().paintEvent(event)
        
        if self.is_animating:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            
            # Animated border
            color = QColor()
            color.setHsv(self.animation_value % 360, 255, 255, 100)
            painter.setPen(QPen(color, 3))
            painter.drawRoundedRect(self.rect().adjusted(1, 1, -1, -1), 5, 5)

class ColorPicker(QWidget):
    """Custom color picker widget"""
    
    color_changed = pyqtSignal(QColor)
    
    def __init__(self):
        super().__init__()
        self.selected_color = QColor(255, 0, 0)
        self.setMinimumSize(200, 150)
        
    def paintEvent(self, event):
        """Paint the color picker"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        width = self.width()
        height = self.height() - 30  # Leave space for hue bar
        
        # Saturation/Value square
        for x in range(width):
            for y in range(height):
                saturation = x / width
                value = 1.0 - (y / height)
                
                color = QColor()
                color.setHsvF(0.0, saturation, value)  # Red hue for demo
                
                painter.setPen(QPen(color))
                painter.drawPoint(x, y)
                
        # Hue bar
        hue_height = 20
        hue_y = height + 10
        
        for x in range(width):
            hue = (x / width) * 360
            color = QColor()
            color.setHsv(int(hue), 255, 255)
            
            painter.setPen(QPen(color))
            painter.drawLine(x, hue_y, x, hue_y + hue_height)
            
    def mousePressEvent(self, event):
        """Handle mouse click"""
        if event.button() == Qt.MouseButton.LeftButton:
            x = event.position().x()
            y = event.position().y()
            
            if y < self.height() - 30:
                # Clicked in saturation/value area
                saturation = x / self.width()
                value = 1.0 - (y / (self.height() - 30))
                
                self.selected_color.setHsvF(0.0, saturation, value)
                self.color_changed.emit(self.selected_color)
                self.update()

class CustomWidgetsTab(QWidget):
    """Tab demonstrating custom widget creation"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Create tab widget for different custom widget categories
        custom_tabs = QTabWidget()
        
        # Custom displays
        custom_tabs.addTab(self.create_display_widgets(), "Custom Displays")
        
        # Custom inputs
        custom_tabs.addTab(self.create_input_widgets(), "Custom Inputs")
        
        # Custom animations
        custom_tabs.addTab(self.create_animation_widgets(), "Animations")
        
        layout.addWidget(custom_tabs)
        
    def create_display_widgets(self):
        """Create custom display widgets"""
        widget = QWidget()
        layout = QGridLayout(widget)
        
        # Digital clock
        clock_group = QGroupBox("Digital Clock")
        clock_layout = QVBoxLayout(clock_group)
        
        self.digital_clock = DigitalClock()
        clock_layout.addWidget(self.digital_clock)
        
        layout.addWidget(clock_group, 0, 0)
        
        # Circular progress bar
        progress_group = QGroupBox("Circular Progress")
        progress_layout = QVBoxLayout(progress_group)
        
        self.circular_progress = CircularProgressBar()
        progress_layout.addWidget(self.circular_progress)
        
        # Progress controls
        progress_controls = QHBoxLayout()
        
        progress_slider = QSlider(Qt.Orientation.Horizontal)
        progress_slider.setRange(0, 100)
        progress_slider.setValue(50)
        progress_slider.valueChanged.connect(self.circular_progress.set_value)
        progress_controls.addWidget(progress_slider)
        
        progress_spin = QSpinBox()
        progress_spin.setRange(0, 100)
        progress_spin.setValue(50)
        progress_spin.valueChanged.connect(self.circular_progress.set_value)
        progress_controls.addWidget(progress_spin)
        
        # Connect slider and spinbox
        progress_slider.valueChanged.connect(progress_spin.setValue)
        progress_spin.valueChanged.connect(progress_slider.setValue)
        
        progress_layout.addLayout(progress_controls)
        
        layout.addWidget(progress_group, 0, 1)
        
        # Color picker
        color_group = QGroupBox("Color Picker")
        color_layout = QVBoxLayout(color_group)
        
        self.color_picker = ColorPicker()
        color_layout.addWidget(self.color_picker)
        
        self.color_display = QLabel("Selected Color")
        self.color_display.setMinimumHeight(30)
        self.color_display.setStyleSheet("background-color: red; border: 1px solid black;")
        color_layout.addWidget(self.color_display)
        
        # Connect color picker
        self.color_picker.color_changed.connect(self.on_color_changed)
        
        layout.addWidget(color_group, 1, 0, 1, 2)
        
        return widget
        
    def create_input_widgets(self):
        """Create custom input widgets"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Animated buttons
        buttons_group = QGroupBox("Animated Buttons")
        buttons_layout = QHBoxLayout(buttons_group)
        
        for i in range(4):
            btn = AnimatedButton(f"Button {i+1}")
            btn.setMinimumHeight(50)
            buttons_layout.addWidget(btn)
            
        layout.addWidget(buttons_group)
        
        # Custom sliders would go here
        sliders_group = QGroupBox("Custom Controls")
        sliders_layout = QVBoxLayout(sliders_group)
        
        sliders_layout.addWidget(QLabel("Custom input widgets can be created by subclassing existing widgets"))
        sliders_layout.addWidget(QLabel("and overriding paint events, mouse events, etc."))
        
        layout.addWidget(sliders_group)
        
        return widget
        
    def create_animation_widgets(self):
        """Create animation demonstration widgets"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Animation examples
        anim_group = QGroupBox("Animation Examples")
        anim_layout = QVBoxLayout(anim_group)
        
        anim_layout.addWidget(QLabel("Custom widgets can include:"))
        anim_layout.addWidget(QLabel("• Timer-based animations"))
        anim_layout.addWidget(QLabel("• Property animations"))
        anim_layout.addWidget(QLabel("• Custom drawing with animations"))
        anim_layout.addWidget(QLabel("• Interactive hover effects"))
        
        layout.addWidget(anim_group)
        
        return widget
        
    def on_color_changed(self, color):
        """Handle color change from color picker"""
        self.color_display.setStyleSheet(f"background-color: {color.name()}; border: 1px solid black;")