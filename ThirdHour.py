import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                           QHBoxLayout, QGridLayout, QLabel, QPushButton, 
                           QLineEdit, QTextEdit, QStackedWidget, QMessageBox,
                           QTableWidget, QTableWidgetItem, QHeaderView,
                           QComboBox, QSpinBox, QDateEdit, QCheckBox,
                           QDialog, QDialogButtonBox, QFormLayout, QGroupBox)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont

# PART 1: Advanced Table Operations
class TableDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.load_sample_data()
    
    def initUI(self):
        self.setWindowTitle('Table Operations Demo')
        self.setGeometry(100, 100, 800, 600)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Title
        title = QLabel("Employee Management System")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        add_btn = QPushButton("Add Employee")
        add_btn.clicked.connect(self.add_employee_dialog)
        add_btn.setStyleSheet("padding: 8px; background-color: #4CAF50; color: white;")
        button_layout.addWidget(add_btn)
        
        edit_btn = QPushButton("Edit Selected")
        edit_btn.clicked.connect(self.edit_selected_employee)
        edit_btn.setStyleSheet("padding: 8px; background-color: #2196F3; color: white;")
        button_layout.addWidget(edit_btn)
        
        delete_btn = QPushButton("Delete Selected")
        delete_btn.clicked.connect(self.delete_selected_employee)
        delete_btn.setStyleSheet("padding: 8px; background-color: #f44336; color: white;")
        button_layout.addWidget(delete_btn)
        
        search_btn = QPushButton("Search")
        search_btn.clicked.connect(self.search_employees)
        search_btn.setStyleSheet("padding: 8px; background-color: #FF9800; color: white;")
        button_layout.addWidget(search_btn)
        
        layout.addLayout(button_layout)
        
        # Search box
        search_layout = QHBoxLayout()
        search_layout.addWidget(QLabel("Search:"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Enter name or department...")
        self.search_input.textChanged.connect(self.filter_table)  # Real-time search
        search_layout.addWidget(self.search_input)
        layout.addLayout(search_layout)
        
        # Create table
        self.table = QTableWidget()
        self.setup_table()
        layout.addWidget(self.table)
        
        # Status bar info
        self.status_label = QLabel("Ready")
        layout.addWidget(self.status_label)
    
    def setup_table(self):
        # Set up columns
        self.table.setColumnCount(6)
        headers = ["ID", "Name", "Department", "Salary", "Start Date", "Active"]
        self.table.setHorizontalHeaderLabels(headers)
        
        # Make table look professional
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setStyleSheet("""
            QTableWidget {
                gridline-color: #d0d0d0;
                background-color: white;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
        """)
        
        # Connect table events
        self.table.cellClicked.connect(self.cell_clicked)
        self.table.cellDoubleClicked.connect(self.edit_selected_employee)
    
    def load_sample_data(self):
        # Sample employee data
        employees = [
            ["001", "John Smith", "Engineering", "75000", "2023-01-15", "Yes"],
            ["002", "Sarah Johnson", "Marketing", "65000", "2023-03-20", "Yes"],
            ["003", "Mike Davis", "Engineering", "80000", "2022-11-10", "Yes"],
            ["004", "Lisa Wilson", "HR", "60000", "2023-05-05", "No"],
            ["005", "Tom Brown", "Sales", "70000", "2023-02-28", "Yes"]
        ]
        
        self.table.setRowCount(len(employees))
        
        for row, employee in enumerate(employees):
            for col, data in enumerate(employee):
                item = QTableWidgetItem(str(data))
                
                # Make ID column read-only
                if col == 0:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                
                # Color coding for Active column
                if col == 5:
                    if data == "Yes":
                        item.setBackground(Qt.green)
                    else:
                        item.setBackground(Qt.red)
                
                self.table.setItem(row, col, item)
        
        self.update_status()
    
    def add_employee_dialog(self):
        dialog = EmployeeDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            employee_data = dialog.get_employee_data()
            self.add_employee_to_table(employee_data)
    
    def add_employee_to_table(self, employee_data):
        row_count = self.table.rowCount()
        self.table.insertRow(row_count)
        
        # Generate new ID
        new_id = f"{row_count + 1:03d}"
        employee_data[0] = new_id
        
        for col, data in enumerate(employee_data):
            item = QTableWidgetItem(str(data))
            if col == 0:  # Make ID read-only
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            if col == 5 and data == "Yes":  # Color coding
                item.setBackground(Qt.green)
            elif col == 5 and data == "No":
                item.setBackground(Qt.red)
            
            self.table.setItem(row_count, col, item)
        
        self.update_status()
        self.status_label.setText(f"Added new employee: {employee_data[1]}")
    
    def edit_selected_employee(self):
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an employee to edit!")
            return
        
        # Get current data
        employee_data = []
        for col in range(self.table.columnCount()):
            item = self.table.item(current_row, col)
            employee_data.append(item.text() if item else "")
        
        dialog = EmployeeDialog(self, employee_data)
        if dialog.exec_() == QDialog.Accepted:
            updated_data = dialog.get_employee_data()
            
            # Update table
            for col, data in enumerate(updated_data):
                item = QTableWidgetItem(str(data))
                if col == 0:  # Keep ID read-only
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                if col == 5 and data == "Yes":  # Color coding
                    item.setBackground(Qt.green)
                elif col == 5 and data == "No":
                    item.setBackground(Qt.red)
                
                self.table.setItem(current_row, col, item)
            
            self.status_label.setText(f"Updated employee: {updated_data[1]}")
    
    def delete_selected_employee(self):
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an employee to delete!")
            return
        
        # Get employee name for confirmation
        name_item = self.table.item(current_row, 1)
        employee_name = name_item.text() if name_item else "Unknown"
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   f"Are you sure you want to delete {employee_name}?",
                                   QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.table.removeRow(current_row)
            self.update_status()
            self.status_label.setText(f"Deleted employee: {employee_name}")
    
    def search_employees(self):
        search_text = self.search_input.text().lower()
        if not search_text:
            self.show_all_rows()
            return
        
        self.filter_table(search_text)
    
    def filter_table(self, search_text=""):
        search_text = search_text.lower()
        
        for row in range(self.table.rowCount()):
            show_row = False
            
            # Search in Name and Department columns
            for col in [1, 2]:  # Name and Department
                item = self.table.item(row, col)
                if item and search_text in item.text().lower():
                    show_row = True
                    break
            
            self.table.setRowHidden(row, not show_row)
    
    def show_all_rows(self):
        for row in range(self.table.rowCount()):
            self.table.setRowHidden(row, False)
    
    def cell_clicked(self, row, column):
        item = self.table.item(row, column)
        if item:
            self.status_label.setText(f"Selected: Row {row+1}, Column {column+1}, Value: {item.text()}")
    
    def update_status(self):
        total_employees = self.table.rowCount()
        active_count = 0
        
        for row in range(total_employees):
            active_item = self.table.item(row, 5)
            if active_item and active_item.text() == "Yes":
                active_count += 1
        
        self.status_label.setText(f"Total Employees: {total_employees}, Active: {active_count}")

# Employee Dialog for Add/Edit
class EmployeeDialog(QDialog):
    def __init__(self, parent=None, employee_data=None):
        super().__init__(parent)
        self.employee_data = employee_data
        self.initUI()
        if employee_data:
            self.populate_fields()
    
    def initUI(self):
        self.setWindowTitle("Employee Information")
        self.setModal(True)
        self.resize(300, 250)
        
        layout = QFormLayout()
        self.setLayout(layout)
        
        # Form fields
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter full name")
        layout.addRow("Name:", self.name_input)
        
        self.department_combo = QComboBox()
        self.department_combo.addItems(["Engineering", "Marketing", "HR", "Sales", "Finance"])
        self.department_combo.setEditable(True)
        layout.addRow("Department:", self.department_combo)
        
        self.salary_input = QSpinBox()
        self.salary_input.setRange(30000, 200000)
        self.salary_input.setSingleStep(5000)
        self.salary_input.setValue(50000)
        layout.addRow("Salary:", self.salary_input)
        
        self.start_date = QDateEdit()
        self.start_date.setDate(QDate.currentDate())
        self.start_date.setCalendarPopup(True)
        layout.addRow("Start Date:", self.start_date)
        
        self.active_checkbox = QCheckBox()
        self.active_checkbox.setChecked(True)
        layout.addRow("Active:", self.active_checkbox)
        
        # Buttons
        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.validate_and_accept)
        button_box.rejected.connect(self.reject)
        layout.addRow(button_box)
    
    def populate_fields(self):
        if self.employee_data:
            self.name_input.setText(self.employee_data[1])
            self.department_combo.setCurrentText(self.employee_data[2])
            self.salary_input.setValue(int(self.employee_data[3]))
            date = QDate.fromString(self.employee_data[4], "yyyy-MM-dd")
            self.start_date.setDate(date)
            self.active_checkbox.setChecked(self.employee_data[5] == "Yes")
    
    def validate_and_accept(self):
        if not self.name_input.text().strip():
            QMessageBox.warning(self, "Validation Error", "Name cannot be empty!")
            return
        
        self.accept()
    
    def get_employee_data(self):
        return [
            "",  # ID will be set by parent
            self.name_input.text(),
            self.department_combo.currentText(),
            str(self.salary_input.value()),
            self.start_date.date().toString("yyyy-MM-dd"),
            "Yes" if self.active_checkbox.isChecked() else "No"
        ]

# PART 2: Complete Application Integration
class CompleteDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_user = ""
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle('Complete PyQt5 Application')
        self.setGeometry(200, 200, 900, 700)
        
        # Create stacked widget
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # Create pages
        self.login_page = self.create_login_page()
        self.main_page = self.create_main_page()
        self.employee_table_page = TableDemo()
        self.settings_page = self.create_settings_page()
        
        # Add pages to stack
        self.stacked_widget.addWidget(self.login_page)
        self.stacked_widget.addWidget(self.main_page)
        self.stacked_widget.addWidget(self.employee_table_page)
        self.stacked_widget.addWidget(self.settings_page)
        
        # Start with login
        self.stacked_widget.setCurrentIndex(0)
    
    def create_login_page(self):
        page = QWidget()
        layout = QVBoxLayout()
        page.setLayout(layout)
        
        # Center the login form
        layout.addStretch()
        
        # Login form
        form_layout = QVBoxLayout()
        form_layout.setAlignment(Qt.AlignCenter)
        
        title = QLabel("Welcome to Employee Management System")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        form_layout.addWidget(title)
        
        self.login_username = QLineEdit()
        self.login_username.setPlaceholderText("Username")
        self.login_username.setMaximumWidth(250)
        form_layout.addWidget(self.login_username)
        
        self.login_password = QLineEdit()
        self.login_password.setPlaceholderText("Password")
        self.login_password.setEchoMode(QLineEdit.Password)
        self.login_password.setMaximumWidth(250)
        self.login_password.returnPressed.connect(self.login_clicked)
        form_layout.addWidget(self.login_password)
        
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login_clicked)
        login_btn.setMaximumWidth(250)
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 12px;
                font-size: 14px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover { background-color: #45a049; }
        """)
        form_layout.addWidget(login_btn)
        
        layout.addLayout(form_layout)
        layout.addStretch()
        
        return page
    
    def create_main_page(self):
        page = QWidget()
        layout = QVBoxLayout()
        page.setLayout(layout)
        
        # Header
        self.welcome_label = QLabel("Welcome!")
        self.welcome_label.setFont(QFont("Arial", 16, QFont.Bold))
        self.welcome_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.welcome_label)
        
        # Quick stats
        stats_layout = QHBoxLayout()
        
        self.total_employees_label = QLabel("Total Employees: 0")
        self.total_employees_label.setStyleSheet("padding: 15px; background-color: #e3f2fd; border-radius: 5px;")
        stats_layout.addWidget(self.total_employees_label)
        
        self.active_employees_label = QLabel("Active: 0")
        self.active_employees_label.setStyleSheet("padding: 15px; background-color: #e8f5e8; border-radius: 5px;")
        stats_layout.addWidget(self.active_employees_label)
        
        layout.addLayout(stats_layout)
        
        # Navigation buttons
        nav_layout = QGridLayout()
        
        employees_btn = QPushButton("Manage Employees")
        employees_btn.clicked.connect(lambda: self.go_to_page(2))
        employees_btn.setStyleSheet("padding: 20px; font-size: 14px; background-color: #2196F3; color: white;")
        nav_layout.addWidget(employees_btn, 0, 0)
        
        settings_btn = QPushButton("Settings")
        settings_btn.clicked.connect(lambda: self.go_to_page(3))
        settings_btn.setStyleSheet("padding: 20px; font-size: 14px; background-color: #FF9800; color: white;")
        nav_layout.addWidget(settings_btn, 0, 1)
        
        reports_btn = QPushButton("Reports")
        reports_btn.clicked.connect(self.show_reports)
        reports_btn.setStyleSheet("padding: 20px; font-size: 14px; background-color: #9C27B0; color: white;")
        nav_layout.addWidget(reports_btn, 1, 0)
        
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.logout)
        logout_btn.setStyleSheet("padding: 20px; font-size: 14px; background-color: #f44336; color: white;")
        nav_layout.addWidget(logout_btn, 1, 1)
        
        layout.addLayout(nav_layout)
        
        # Activity feed
        layout.addWidget(QLabel("Recent Activity:"))
        self.activity_feed = QTextEdit()
        self.activity_feed.setMaximumHeight(200)
        self.activity_feed.setReadOnly(True)
        layout.addWidget(self.activity_feed)
        
        return page
    
    def create_settings_page(self):
        page = QWidget()
        layout = QVBoxLayout()
        page.setLayout(layout)
        
        title = QLabel("Settings")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        layout.addWidget(title)
        
        # Settings groups
        appearance_group = QGroupBox("Appearance")
        appearance_layout = QVBoxLayout()
        
        self.dark_mode_cb = QCheckBox("Dark Mode")
        self.dark_mode_cb.stateChanged.connect(self.toggle_dark_mode)
        appearance_layout.addWidget(self.dark_mode_cb)
        
        appearance_group.setLayout(appearance_layout)
        layout.addWidget(appearance_group)
        
        # Back button
        back_btn = QPushButton("Back to Dashboard")
        back_btn.clicked.connect(lambda: self.go_to_page(1))
        back_btn.setStyleSheet("padding: 10px; margin-top: 20px;")
        layout.addWidget(back_btn)
        
        return page
    
    # Navigation methods
    def go_to_page(self, index):
        self.stacked_widget.setCurrentIndex(index)
        if index == 1:  # Main dashboard
            self.update_dashboard_stats()
        elif index == 2:  # Employee table
            self.activity_feed.append(f"[{QDate.currentDate().toString()}] Viewed employee management")
    
    def login_clicked(self):
        username = self.login_username.text()
        password = self.login_password.text()
        
        if username and password:
            self.current_user = username
            self.welcome_label.setText(f"Welcome back, {username}!")
            self.activity_feed.clear()
            self.activity_feed.append(f"[{QDate.currentDate().toString()}] User {username} logged in")
            self.go_to_page(1)
        else:
            QMessageBox.warning(self, "Error", "Please enter both username and password!")
    
    def logout(self):
        self.current_user = ""
        self.login_username.clear()
        self.login_password.clear()
        self.go_to_page(0)
    
    def update_dashboard_stats(self):
        # Get stats from employee table
        table = self.employee_table_page.table
        total = table.rowCount()
        active = 0
        
        for row in range(total):
            item = table.item(row, 5)
            if item and item.text() == "Yes":
                active += 1
        
        self.total_employees_label.setText(f"Total Employees: {total}")
        self.active_employees_label.setText(f"Active: {active}")
    
    def show_reports(self):
        QMessageBox.information(self, "Reports", "Reports feature coming soon!")
        self.activity_feed.append(f"[{QDate.currentDate().toString()}] Viewed reports")
    
    def toggle_dark_mode(self, state):
        if state == 2:
            self.setStyleSheet("QWidget { background-color: #2b2b2b; color: white; }")
        else:
            self.setStyleSheet("")

def main():
    app = QApplication(sys.argv)
    
    # Show complete application
    complete_app = CompleteDashboard()
    complete_app.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()


'''
Hour 3 Complete! Here's What You've Mastered:
Part 1: Advanced Tables (40 mins)
Core Table Operations:

Advanced Features You Learned:

CRUD Operations - Create, Read, Update, Delete records
Real-time Search - Filter table as you type
Dialog Forms - Professional add/edit interfaces
Data Validation - Input checking and error handling
Visual Feedback - Color coding, status updates
Row Selection - Professional table interactions

Part 2: Complete Integration (20 mins)
Professional App Architecture:

Multi-page navigation with data persistence
Dashboard with live statistics
Settings page with theme switching
Activity logging for user actions
Form validation and error handling
Professional styling throughout


'''