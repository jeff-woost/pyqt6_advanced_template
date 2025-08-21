"""
Graphics Tab
Demonstrates graphics and painting capabilities
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QTabWidget, QGroupBox, QPushButton, QLabel,
    QSlider, QSpinBox, QComboBox, QCheckBox
)
from PyQt6.QtCore import Qt, QTimer, QRectF, QPointF
from PyQt6.QtGui import (
    QPainter, QColor, QPen, QBrush, QLinearGradient,
    QRadialGradient, QFont, QPainterPath, QPixmap,
    QPolygonF
)
import math
import os

class PaintingWidget(QWidget):
    """Custom widget for painting demonstrations"""
    
    def __init__(self):
        super().__init__()
        self.demo_type = "shapes"
        self.animation_step = 0
        self.setMinimumSize(400, 300)
        
        # Animation timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(50)  # 20 FPS
        
    def set_demo_type(self, demo_type):
        """Set the type of demonstration"""
        self.demo_type = demo_type
        self.update()
        
    def animate(self):
        """Animation step"""
        self.animation_step += 1
        if self.animation_step > 360:
            self.animation_step = 0
        self.update()
        
    def paintEvent(self, event):
        """Paint event handler"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        if self.demo_type == "shapes":
            self.draw_shapes(painter)
        elif self.demo_type == "gradients":
            self.draw_gradients(painter)
        elif self.demo_type == "paths":
            self.draw_paths(painter)
        elif self.demo_type == "animation":
            self.draw_animation(painter)
            
    def draw_shapes(self, painter):
        """Draw basic shapes"""
        width = self.width()
        height = self.height()
        
        # Rectangle
        painter.setPen(QPen(QColor(255, 0, 0), 2))
        painter.setBrush(QBrush(QColor(255, 0, 0, 100)))
        painter.drawRect(20, 20, 100, 60)
        
        # Ellipse
        painter.setPen(QPen(QColor(0, 255, 0), 2))
        painter.setBrush(QBrush(QColor(0, 255, 0, 100)))
        painter.drawEllipse(140, 20, 100, 60)
        
        # Line
        painter.setPen(QPen(QColor(0, 0, 255), 3))
        painter.drawLine(20, 100, 240, 150)
        
        # Polygon
        polygon = QPolygonF([
            QPointF(280, 40),
            QPointF(340, 20),
            QPointF(360, 80),
            QPointF(300, 80)
        ])
        painter.setPen(QPen(QColor(255, 0, 255), 2))
        painter.setBrush(QBrush(QColor(255, 0, 255, 100)))
        painter.drawPolygon(polygon)
        
        # Text
        painter.setPen(QPen(QColor(0, 0, 0)))
        painter.setFont(QFont("Arial", 16))
        painter.drawText(20, height - 40, "PyQt6 Graphics Demo")
        
    def draw_gradients(self, painter):
        """Draw gradient examples"""
        width = self.width()
        height = self.height()
        
        # Linear gradient
        linear_gradient = QLinearGradient(0, 0, 200, 0)
        linear_gradient.setColorAt(0, QColor(255, 0, 0))
        linear_gradient.setColorAt(0.5, QColor(255, 255, 0))
        linear_gradient.setColorAt(1, QColor(0, 255, 0))
        
        painter.setBrush(QBrush(linear_gradient))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRect(20, 20, 200, 100)
        
        # Radial gradient
        radial_gradient = QRadialGradient(320, 70, 80)
        radial_gradient.setColorAt(0, QColor(255, 255, 255))
        radial_gradient.setColorAt(0.7, QColor(0, 0, 255))
        radial_gradient.setColorAt(1, QColor(0, 0, 0))
        
        painter.setBrush(QBrush(radial_gradient))
        painter.drawEllipse(240, 20, 160, 100)
        
        # Conical gradient
        from PyQt6.QtGui import QConicalGradient
        conical_gradient = QConicalGradient(100, 200, 0)
        conical_gradient.setColorAt(0, QColor(255, 0, 0))
        conical_gradient.setColorAt(0.33, QColor(0, 255, 0))
        conical_gradient.setColorAt(0.66, QColor(0, 0, 255))
        conical_gradient.setColorAt(1, QColor(255, 0, 0))
        
        painter.setBrush(QBrush(conical_gradient))
        painter.drawEllipse(20, 150, 160, 100)
        
    def draw_paths(self, painter):
        """Draw complex paths"""
        path = QPainterPath()
        
        # Create a complex path
        path.moveTo(50, 50)
        path.cubicTo(100, 25, 150, 75, 200, 50)
        path.lineTo(250, 100)
        path.quadTo(200, 150, 150, 100)
        path.lineTo(100, 150)
        path.closeSubpath()
        
        # Draw filled path
        painter.setPen(QPen(QColor(0, 0, 255), 2))
        painter.setBrush(QBrush(QColor(100, 150, 255, 150)))
        painter.drawPath(path)
        
        # Draw path outline only
        path2 = QPainterPath()
        path2.addEllipse(300, 50, 80, 80)
        path2.addRect(320, 70, 40, 40)
        
        painter.setPen(QPen(QColor(255, 0, 0), 3))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(path2)
        
    def draw_animation(self, painter):
        """Draw animated graphics"""
        width = self.width()
        height = self.height()
        center_x = width // 2
        center_y = height // 2
        
        # Rotating squares
        painter.translate(center_x, center_y)
        
        for i in range(8):
            painter.save()
            painter.rotate(self.animation_step + i * 45)
            
            color = QColor()
            color.setHsv((self.animation_step + i * 45) % 360, 255, 255, 150)
            painter.setBrush(QBrush(color))
            painter.setPen(Qt.PenStyle.NoPen)
            
            painter.drawRect(-20, -100, 40, 40)
            painter.restore()
            
        # Pulsing circle
        radius = 30 + 20 * math.sin(math.radians(self.animation_step * 4))
        painter.setBrush(QBrush(QColor(255, 255, 255, 200)))
        painter.setPen(QPen(QColor(0, 0, 0), 2))
        painter.drawEllipse(-radius, -radius, radius * 2, radius * 2)

class GraphicsTab(QWidget):
    """Tab demonstrating graphics and painting"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QHBoxLayout(self)
        
        # Left panel - controls
        controls_group = QGroupBox("Graphics Controls")
        controls_layout = QVBoxLayout(controls_group)
        
        # Demo type selection
        controls_layout.addWidget(QLabel("Demo Type:"))
        self.demo_combo = QComboBox()
        self.demo_combo.addItems(["shapes", "gradients", "paths", "animation"])
        self.demo_combo.currentTextChanged.connect(self.change_demo_type)
        controls_layout.addWidget(self.demo_combo)
        
        # Graphics options
        controls_layout.addWidget(QLabel("Options:"))
        
        self.antialiasing_check = QCheckBox("Antialiasing")
        self.antialiasing_check.setChecked(True)
        controls_layout.addWidget(self.antialiasing_check)
        
        self.animation_check = QCheckBox("Enable Animation")
        self.animation_check.setChecked(True)
        self.animation_check.toggled.connect(self.toggle_animation)
        controls_layout.addWidget(self.animation_check)
        
        # Animation speed
        controls_layout.addWidget(QLabel("Animation Speed:"))
        self.speed_slider = QSlider(Qt.Orientation.Horizontal)
        self.speed_slider.setRange(1, 10)
        self.speed_slider.setValue(5)
        self.speed_slider.valueChanged.connect(self.change_animation_speed)
        controls_layout.addWidget(self.speed_slider)
        
        controls_layout.addStretch()
        controls_group.setMaximumWidth(200)
        layout.addWidget(controls_group)
        
        # Right panel - painting widget
        painting_group = QGroupBox("Graphics Display")
        painting_layout = QVBoxLayout(painting_group)
        
        self.painting_widget = PaintingWidget()
        painting_layout.addWidget(self.painting_widget)
        
        layout.addWidget(painting_group)
        
        return widget
        
    def change_demo_type(self, demo_type):
        """Change the graphics demonstration type"""
        self.painting_widget.set_demo_type(demo_type)
        return
        
    def toggle_animation(self, enabled):
        """Toggle animation on/off"""
        if enabled:
            self.painting_widget.timer.start()
        else:
            self.painting_widget.timer.stop()
        return
            
    def change_animation_speed(self, speed):
        """Change animation speed"""
        interval = 110 - (speed * 10)  # Faster = shorter interval
        self.painting_widget.timer.setInterval(interval)
        return