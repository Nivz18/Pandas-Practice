import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                           QHBoxLayout, QGridLayout, QLabel, QPushButton, 
                           QLineEdit, QTextEdit)
from PyQt5.QtCore import Qt

class BasicPyQt5Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        # Set window properties
        self.setWindowTitle('PyQt5 Learning - Hour 1')
        self.setGeometry(100, 100, 600, 500)
        
        # Create central widget (required for QMainWindow)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create main layout
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Section 1: Basic Widgets Demo
        self.create_basic_widgets_section(main_layout)
        
        # Section 2: Layout Demo
        self.create_layout_demo_section(main_layout)
        
        # Section 3: Styled Widgets
        self.create_styled_section(main_layout)
        
        # Apply some basic styling to the window
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f0f0;
            }
            QLabel {
                font-size: 12px;
                margin: 5px;
            }
        """)
    
    def create_basic_widgets_section(self, parent_layout):
        """Demonstrates basic widgets"""
        # Section header
        header = QLabel("1. Basic Widgets")
        header.setStyleSheet("font-size: 16px; font-weight: bold; color: #333;")
        parent_layout.addWidget(header)
        
        # QLabel examples
        simple_label = QLabel("This is a simple QLabel")
        parent_layout.addWidget(simple_label)
        
        # QLineEdit (single line text input)
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText("Type something here...")
        parent_layout.addWidget(self.line_edit)
        
        # QPushButton
        simple_button = QPushButton("Click Me!")
        parent_layout.addWidget(simple_button)
        
        # QTextEdit (multi-line text input)
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Multi-line text area...")
        self.text_edit.setMaximumHeight(80)
        parent_layout.addWidget(self.text_edit)
    
    def create_layout_demo_section(self, parent_layout):
        """Demonstrates different layout types"""
        # Section header
        header = QLabel("2. Layout Examples")
        header.setStyleSheet("font-size: 16px; font-weight: bold; color: #333;")
        parent_layout.addWidget(header)
        
        # Horizontal Layout Demo
        h_layout_widget = QWidget()
        h_layout = QHBoxLayout()
        h_layout_widget.setLayout(h_layout)
        
        h_layout.addWidget(QLabel("Horizontal:"))
        h_layout.addWidget(QPushButton("Button 1"))
        h_layout.addWidget(QPushButton("Button 2"))
        h_layout.addWidget(QPushButton("Button 3"))
        
        parent_layout.addWidget(h_layout_widget)
        
        # Grid Layout Demo
        grid_widget = QWidget()
        grid_layout = QGridLayout()
        grid_widget.setLayout(grid_layout)
        
        # Add widgets to grid (row, column)
        grid_layout.addWidget(QLabel("Grid Layout:"), 0, 0)
        grid_layout.addWidget(QPushButton("(0,1)"), 0, 1)
        grid_layout.addWidget(QPushButton("(0,2)"), 0, 2)
        grid_layout.addWidget(QPushButton("(1,0)"), 1, 0)
        grid_layout.addWidget(QPushButton("(1,1)"), 1, 1)
        grid_layout.addWidget(QPushButton("(1,2)"), 1, 2)
        
        parent_layout.addWidget(grid_widget)
    
    def create_styled_section(self, parent_layout):
        """Demonstrates basic styling"""
        # Section header
        header = QLabel("3. Styled Widgets")
        header.setStyleSheet("font-size: 16px; font-weight: bold; color: #333;")
        parent_layout.addWidget(header)
        
        # Styled button
        styled_button = QPushButton("Styled Button")
        styled_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        parent_layout.addWidget(styled_button)
        
        # Styled text input
        styled_input = QLineEdit()
        styled_input.setPlaceholderText("Styled input field...")
        styled_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #ddd;
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #4CAF50;
            }
        """)
        parent_layout.addWidget(styled_input)

# Practice Project: Simple Calculator Interface
class CalculatorInterface(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle('Calculator Interface - Practice')
        self.setGeometry(150, 150, 300, 400)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Display area
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setStyleSheet("""
            QLineEdit {
                font-size: 24px;
                padding: 10px;
                border: 2px solid #333;
                background-color: #000;
                color: #0f0;
            }
        """)
        layout.addWidget(self.display)
        
        # Button grid
        button_layout = QGridLayout()
        
        # Calculator buttons (just interface, no functionality yet)
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '', '.', '=']
        ]
        
        for row, button_row in enumerate(buttons):
            for col, button_text in enumerate(button_row):
                if button_text:  # Skip empty buttons
                    button = QPushButton(button_text)
                    button.setMinimumHeight(60)
                    
                    # Style different button types
                    if button_text in ['C', '±', '%']:
                        button.setStyleSheet("background-color: #a6a6a6; font-size: 18px;")
                    elif button_text in ['÷', '×', '-', '+', '=']:
                        button.setStyleSheet("background-color: #ff9500; color: white; font-size: 18px;")
                    else:
                        button.setStyleSheet("background-color: #333; color: white; font-size: 18px;")
                    
                    # Special handling for '0' button (spans 2 columns)
                    if button_text == '0':
                        button_layout.addWidget(button, row, col, 1, 2)
                    else:
                        button_layout.addWidget(button, row, col)
        
        layout.addLayout(button_layout)

def main():
    # Create the application
    app = QApplication(sys.argv)
    
    # Create and show the basic widgets window
    basic_window = BasicPyQt5Window()
    basic_window.show()
    
    # Create and show the calculator practice project
    calculator_window = CalculatorInterface()
    calculator_window.show()
    
    # Run the application
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()

'''
Hour 1: Setup & Core Basics (60 mins)
Basic Window & Widgets (50 mins)

Create main window with QApplication and QMainWindow
Learn key widgets: QLabel, QPushButton, QLineEdit, QTextEdit
Understanding layouts: QVBoxLayout, QHBoxLayout, QGridLayout

'''