import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                           QHBoxLayout, QGridLayout, QLabel, QPushButton, 
                           QLineEdit, QTextEdit, QStackedWidget, QMessageBox,
                           QSpinBox, QCheckBox, QComboBox)
from PyQt5.QtCore import Qt

# PART 1: Event Handling Examples
class EventHandlingDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.click_count = 0
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle('Event Handling Demo')
        self.setGeometry(100, 100, 500, 400)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Section 1: Basic Button Clicks
        layout.addWidget(QLabel("1. Basic Button Events"))
        
        # Simple click counter
        self.count_label = QLabel(f"Click count: {self.click_count}")
        layout.addWidget(self.count_label)
        
        click_button = QPushButton("Click Me!")
        click_button.clicked.connect(self.increment_counter)
        layout.addWidget(click_button)
        
        # Button with lambda function
        lambda_button = QPushButton("Lambda Button")
        lambda_button.clicked.connect(lambda: self.show_message("Lambda function called!"))
        layout.addWidget(lambda_button)
        
        # Section 2: Text Input Events
        layout.addWidget(QLabel("2. Text Input Events"))
        
        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Type here to see real-time updates...")
        self.text_input.textChanged.connect(self.on_text_changed)  # Real-time
        self.text_input.returnPressed.connect(self.on_enter_pressed)  # Enter key
        layout.addWidget(self.text_input)
        
        self.text_display = QLabel("You typed: ")
        layout.addWidget(self.text_display)
        
        # Section 3: Multiple Widget Interactions
        layout.addWidget(QLabel("3. Widget Interactions"))
        
        # Spin box that controls label
        self.spinbox = QSpinBox()
        self.spinbox.setRange(0, 100)
        self.spinbox.valueChanged.connect(self.update_progress)
        layout.addWidget(self.spinbox)
        
        self.progress_label = QLabel("Progress: 0%")
        layout.addWidget(self.progress_label)
        
        # Checkbox that enables/disables button
        self.checkbox = QCheckBox("Enable Special Button")
        self.checkbox.stateChanged.connect(self.toggle_button)
        layout.addWidget(self.checkbox)
        
        self.special_button = QPushButton("Special Button (Disabled)")
        self.special_button.setEnabled(False)
        self.special_button.clicked.connect(lambda: self.show_message("Special button clicked!"))
        layout.addWidget(self.special_button)
        
        # Combo box event
        self.combo = QComboBox()
        self.combo.addItems(["Red", "Green", "Blue", "Yellow"])
        self.combo.currentTextChanged.connect(self.change_background_color)
        layout.addWidget(self.combo)
    
    # Event handler methods
    def increment_counter(self):
        self.click_count += 1
        self.count_label.setText(f"Click count: {self.click_count}")
    
    def show_message(self, message):
        QMessageBox.information(self, "Message", message)
    
    def on_text_changed(self, text):
        self.text_display.setText(f"You typed: {text}")
    
    def on_enter_pressed(self):
        text = self.text_input.text()
        self.show_message(f"You pressed Enter! Text: '{text}'")
    
    def update_progress(self, value):
        self.progress_label.setText(f"Progress: {value}%")
    
    def toggle_button(self, state):
        is_checked = state == 2  # 2 = checked, 0 = unchecked
        self.special_button.setEnabled(is_checked)
        if is_checked:
            self.special_button.setText("Special Button (Enabled)")
        else:
            self.special_button.setText("Special Button (Disabled)")
    
    def change_background_color(self, color):
        color_map = {
            "Red": "#ffcccc",
            "Green": "#ccffcc", 
            "Blue": "#ccccff",
            "Yellow": "#ffffcc"
        }
        self.setStyleSheet(f"QMainWindow {{ background-color: {color_map.get(color, '#ffffff')}; }}")

# PART 2: Multi-Page Navigation System
class LoginPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Title
        title = QLabel("Login Page")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin: 20px;")
        layout.addWidget(title)
        
        # Login form
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setStyleSheet("padding: 10px; font-size: 14px; margin: 5px;")
        layout.addWidget(self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet("padding: 10px; font-size: 14px; margin: 5px;")
        layout.addWidget(self.password_input)
        
        # Login button
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login_clicked)
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 15px;
                font-size: 16px;
                border: none;
                border-radius: 5px;
                margin: 10px;
            }
            QPushButton:hover { background-color: #45a049; }
        """)
        layout.addWidget(login_btn)
    
    def login_clicked(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        if username and password:
            # Pass username to main page
            self.main_app.set_user_data(username)
            self.main_app.go_to_main_page()
        else:
            QMessageBox.warning(self, "Error", "Please enter both username and password!")

class MainDashboard(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Welcome message (will be updated with username)
        self.welcome_label = QLabel("Welcome to Dashboard!")
        self.welcome_label.setAlignment(Qt.AlignCenter)
        self.welcome_label.setStyleSheet("font-size: 20px; margin: 20px;")
        layout.addWidget(self.welcome_label)
        
        # Dashboard buttons
        button_layout = QHBoxLayout()
        
        profile_btn = QPushButton("View Profile")
        profile_btn.clicked.connect(lambda: self.main_app.go_to_settings_page())
        profile_btn.setStyleSheet("padding: 15px; font-size: 14px;")
        button_layout.addWidget(profile_btn)
        
        data_btn = QPushButton("View Data")
        data_btn.clicked.connect(lambda: self.show_data_info())
        data_btn.setStyleSheet("padding: 15px; font-size: 14px;")
        button_layout.addWidget(data_btn)
        
        layout.addLayout(button_layout)
        
        # Activity log
        self.activity_log = QTextEdit()
        self.activity_log.setReadOnly(True)
        self.activity_log.setMaximumHeight(200)
        self.activity_log.append("Dashboard loaded successfully!")
        layout.addWidget(QLabel("Activity Log:"))
        layout.addWidget(self.activity_log)
        
        # Logout button
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.main_app.logout)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                padding: 10px;
                margin: 10px;
            }
            QPushButton:hover { background-color: #d32f2f; }
        """)
        layout.addWidget(logout_btn)
    
    def update_welcome_message(self, username):
        self.welcome_label.setText(f"Welcome back, {username}!")
        self.activity_log.append(f"User {username} logged in successfully!")
    
    def show_data_info(self):
        self.activity_log.append("Data view requested...")
        QMessageBox.information(self, "Data", "This would show your data tables!")

class SettingsPage(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Title
        title = QLabel("Settings Page")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin: 20px;")
        layout.addWidget(title)
        
        # Settings options
        self.notifications = QCheckBox("Enable Notifications")
        self.notifications.setChecked(True)
        layout.addWidget(self.notifications)
        
        self.dark_mode = QCheckBox("Dark Mode")
        self.dark_mode.stateChanged.connect(self.toggle_dark_mode)
        layout.addWidget(self.dark_mode)
        
        # Theme selection
        layout.addWidget(QLabel("Select Theme:"))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Light", "Dark", "Blue", "Green"])
        self.theme_combo.currentTextChanged.connect(self.change_theme)
        layout.addWidget(self.theme_combo)
        
        # Save button
        save_btn = QPushButton("Save Settings")
        save_btn.clicked.connect(self.save_settings)
        save_btn.setStyleSheet("padding: 15px; background-color: #2196F3; color: white;")
        layout.addWidget(save_btn)
        
        # Back button
        back_btn = QPushButton("Back to Dashboard")
        back_btn.clicked.connect(self.main_app.go_to_main_page)
        back_btn.setStyleSheet("padding: 10px; margin-top: 20px;")
        layout.addWidget(back_btn)
    
    def toggle_dark_mode(self, state):
        if state == 2:  # Checked
            self.main_app.setStyleSheet("QWidget { background-color: #2b2b2b; color: white; }")
        else:
            self.main_app.setStyleSheet("")
    
    def change_theme(self, theme):
        themes = {
            "Light": "",
            "Dark": "QWidget { background-color: #2b2b2b; color: white; }",
            "Blue": "QWidget { background-color: #e3f2fd; }",
            "Green": "QWidget { background-color: #e8f5e8; }"
        }
        self.main_app.setStyleSheet(themes.get(theme, ""))
    
    def save_settings(self):
        QMessageBox.information(self, "Settings", "Settings saved successfully!")

# MAIN APPLICATION - Navigation Controller
class MultiPageApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_user = ""
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle('Multi-Page App - Navigation Demo')
        self.setGeometry(150, 150, 600, 500)
        
        # Create stacked widget for page management
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # Create pages
        self.login_page = LoginPage(self)
        self.main_dashboard = MainDashboard(self)
        self.settings_page = SettingsPage(self)
        
        # Add pages to stack
        self.stacked_widget.addWidget(self.login_page)      # Index 0
        self.stacked_widget.addWidget(self.main_dashboard)  # Index 1
        self.stacked_widget.addWidget(self.settings_page)   # Index 2
        
        # Start with login page
        self.stacked_widget.setCurrentIndex(0)
    
    # Navigation methods
    def go_to_login_page(self):
        self.stacked_widget.setCurrentIndex(0)
    
    def go_to_main_page(self):
        self.stacked_widget.setCurrentIndex(1)
    
    def go_to_settings_page(self):
        self.stacked_widget.setCurrentIndex(2)
    
    # Data passing between pages
    def set_user_data(self, username):
        self.current_user = username
        self.main_dashboard.update_welcome_message(username)
    
    def logout(self):
        self.current_user = ""
        self.go_to_login_page()
        # Clear login form
        self.login_page.username_input.clear()
        self.login_page.password_input.clear()

def main():
    app = QApplication(sys.argv)
    
    # Show event handling demo
    event_demo = EventHandlingDemo()
    event_demo.show()
    
    # Show navigation demo
    navigation_app = MultiPageApp()
    navigation_app.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()

'''
Hour 2 Breakdown: Event Handling & Navigation


Part 1: Event Handling (30 mins)
Key Concepts You Just Learned:

Signal-Slot Connections
Lambda Functions for Quick Events
Different Event Types

clicked - button presses
textChanged - real-time text input
returnPressed - Enter key
valueChanged - spinbox/slider changes
stateChanged - checkbox toggles
currentTextChanged - combobox selection


Part 2: Page Navigation (30 mins)
Key Navigation Concepts:
QStackedWidget - The core of page navigation
Passing Data Between Pages
Page Communication
Parent app controls navigation
Child pages reference parent to trigger navigation
Data flows through the main controller


'''