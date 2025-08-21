"""
Data Visualization Tab
Demonstrates data visualization widgets
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QTabWidget, QGroupBox, QPushButton, QLabel,
    QSlider, QSpinBox, QComboBox, QTableWidget,
    QTableWidgetItem, QApplication
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush, QFont
import random
import math

class ChartWidget(QWidget):
    """Custom chart widget"""
    
    def __init__(self, chart_type="bar"):
        super().__init__()
        self.chart_type = chart_type
        self.data = [random.randint(10, 100) for _ in range(8)]
        self.labels = [f"Item {i+1}" for i in range(8)]
        self.setMinimumSize(300, 200)
        
    def set_chart_type(self, chart_type):
        """Set the chart type"""
        self.chart_type = chart_type
        self.update()
        
    def set_data(self, data):
        """Set chart data"""
        self.data = data
        self.update()
        
    def paintEvent(self, event):
        """Paint the chart"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        if self.chart_type == "bar":
            self.draw_bar_chart(painter)
        elif self.chart_type == "line":
            self.draw_line_chart(painter)
        elif self.chart_type == "pie":
            self.draw_pie_chart(painter)
        elif self.chart_type == "area":
            self.draw_area_chart(painter)
            
    def draw_bar_chart(self, painter):
        """Draw a bar chart"""
        width = self.width() - 60
        height = self.height() - 60
        margin = 30
        
        if not self.data:
            return
            
        max_value = max(self.data)
        bar_width = width // len(self.data)
        
        # Draw bars
        for i, value in enumerate(self.data):
            bar_height = (value / max_value) * height
            x = margin + i * bar_width
            y = margin + height - bar_height
            
            color = QColor()
            color.setHsv((i * 45) % 360, 200, 200)
            painter.setBrush(QBrush(color))
            painter.setPen(QPen(QColor(0, 0, 0), 1))
            
            painter.drawRect(x + 5, y, bar_width - 10, bar_height)
            
            # Draw value labels
            painter.setPen(QPen(QColor(0, 0, 0)))
            painter.setFont(QFont("Arial", 8))
            painter.drawText(x + bar_width//2 - 10, y - 5, str(value))
            
    def draw_line_chart(self, painter):
        """Draw a line chart"""
        width = self.width() - 60
        height = self.height() - 60
        margin = 30
        
        if len(self.data) < 2:
            return
            
        max_value = max(self.data)
        point_width = width / (len(self.data) - 1)
        
        # Draw grid
        painter.setPen(QPen(QColor(200, 200, 200), 1))
        for i in range(5):
            y = margin + (height * i) // 4
            painter.drawLine(margin, y, margin + width, y)
            
        # Draw line
        painter.setPen(QPen(QColor(0, 100, 200), 3))
        
        for i in range(len(self.data) - 1):
            x1 = margin + i * point_width
            y1 = margin + height - (self.data[i] / max_value) * height
            x2 = margin + (i + 1) * point_width
            y2 = margin + height - (self.data[i + 1] / max_value) * height
            
            painter.drawLine(int(x1), int(y1), int(x2), int(y2))
            
        # Draw points
        painter.setBrush(QBrush(QColor(200, 50, 50)))
        painter.setPen(QPen(QColor(0, 0, 0), 2))
        
        for i, value in enumerate(self.data):
            x = margin + i * point_width
            y = margin + height - (value / max_value) * height
            painter.drawEllipse(int(x - 4), int(y - 4), 8, 8)
            
    def draw_pie_chart(self, painter):
        """Draw a pie chart"""
        width = self.width()
        height = self.height()
        size = min(width, height) - 60
        margin = 30
        
        if not self.data:
            return
            
        total = sum(self.data)
        start_angle = 0
        
        center_x = width // 2
        center_y = height // 2
        
        for i, value in enumerate(self.data):
            span_angle = int((value / total) * 360 * 16)  # Qt uses 1/16th degrees
            
            color = QColor()
            color.setHsv((i * 45) % 360, 200, 200)
            painter.setBrush(QBrush(color))
            painter.setPen(QPen(QColor(0, 0, 0), 2))
            
            painter.drawPie(center_x - size//2, center_y - size//2, 
                           size, size, start_angle, span_angle)
            
            start_angle += span_angle
            
    def draw_area_chart(self, painter):
        """Draw an area chart"""
        width = self.width() - 60
        height = self.height() - 60
        margin = 30
        
        if len(self.data) < 2:
            return
            
        max_value = max(self.data)
        point_width = width / (len(self.data) - 1)
        
        # Create path for area
        from PyQt6.QtGui import QPainterPath
        path = QPainterPath()
        
        # Start from bottom left
        path.moveTo(margin, margin + height)
        
        # Add points
        for i, value in enumerate(self.data):
            x = margin + i * point_width
            y = margin + height - (value / max_value) * height
            path.lineTo(x, y)
            
        # Close to bottom right
        path.lineTo(margin + width, margin + height)
        path.closeSubpath()
        
        # Draw filled area
        painter.setBrush(QBrush(QColor(100, 150, 255, 100)))
        painter.setPen(QPen(QColor(0, 100, 200), 2))
        painter.drawPath(path)

class DataVisualizationTab(QWidget):
    """Tab demonstrating data visualization"""
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_timer()
        
    def init_ui(self):
        """Initialize the UI"""
        layout = QVBoxLayout(self)
        
        # Controls
        controls_group = QGroupBox("Chart Controls")
        controls_layout = QHBoxLayout(controls_group)
        
        controls_layout.addWidget(QLabel("Chart Type:"))
        self.chart_combo = QComboBox()
        self.chart_combo.addItems(["bar", "line", "pie", "area"])
        self.chart_combo.currentTextChanged.connect(self.change_chart_type)
        controls_layout.addWidget(self.chart_combo)
        
        self.animate_btn = QPushButton("Animate Data")
        self.animate_btn.setCheckable(True)
        self.animate_btn.toggled.connect(self.toggle_animation)
        controls_layout.addWidget(self.animate_btn)
        
        self.randomize_btn = QPushButton("Randomize Data")
        self.randomize_btn.clicked.connect(self.randomize_data)
        controls_layout.addWidget(self.randomize_btn)
        
        controls_layout.addStretch()
        layout.addWidget(controls_group)
        
        # Charts
        charts_layout = QHBoxLayout()
        
        # Chart widget
        chart_group = QGroupBox("Chart Display")
        chart_layout = QVBoxLayout(chart_group)
        
        self.chart_widget = ChartWidget()
        chart_layout.addWidget(self.chart_widget)
        
        charts_layout.addWidget(chart_group)
        
        # Data table
        data_group = QGroupBox("Data Table")
        data_layout = QVBoxLayout(data_group)
        
        self.data_table = QTableWidget(8, 2)
        self.data_table.setHorizontalHeaderLabels(["Label", "Value"])
        self.update_data_table()
        
        data_layout.addWidget(self.data_table)
        data_group.setMaximumWidth(250)
        charts_layout.addWidget(data_group)
        
        layout.addLayout(charts_layout)
        
    def setup_timer(self):
        """Setup animation timer"""
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.animate_data)
        
    def change_chart_type(self, chart_type):
        """Change chart type"""
        self.chart_widget.set_chart_type(chart_type)
        
    def toggle_animation(self, enabled):
        """Toggle data animation"""
        if enabled:
            self.animation_timer.start(200)
        else:
            self.animation_timer.stop()
            
    def animate_data(self):
        """Animate chart data"""
        new_data = []
        for value in self.chart_widget.data:
            change = random.randint(-5, 5)
            new_value = max(10, min(100, value + change))
            new_data.append(new_value)
            
        self.chart_widget.set_data(new_data)
        self.update_data_table()
        
    def randomize_data(self):
        """Randomize chart data"""
        new_data = [random.randint(10, 100) for _ in range(8)]
        self.chart_widget.set_data(new_data)
        self.update_data_table()
        
    def update_data_table(self):
        """Update the data table"""
        for i, (label, value) in enumerate(zip(self.chart_widget.labels, self.chart_widget.data)):
            self.data_table.setItem(i, 0, QTableWidgetItem(label))
            self.data_table.setItem(i, 1, QTableWidgetItem(str(value)))