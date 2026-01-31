"""
Chemical Equipment Visualizer - Professional Desktop Application
Clean UI with proper scrolling, no overlaps, smooth UX
"""

import sys
import requests
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
from collections import Counter

plt.style.use('default')

# API Configuration
API_URL = 'http://localhost:8000/api'

# Professional Color Palette
PRIMARY = '#4F46E5'       # Indigo
PRIMARY_LIGHT = '#6366F1'
SECONDARY = '#10B981'     # Green
ACCENT = '#F59E0B'        # Amber
DANGER = '#EF4444'        # Red
BG_LIGHT = '#F9FAFB'      # Very light gray
BG_WHITE = '#FFFFFF'
TEXT_PRIMARY = '#111827'
TEXT_SECONDARY = '#6B7280'
BORDER = '#E5E7EB'


class RoundedButton(QPushButton):
    """Modern rounded button with hover effects"""
    def __init__(self, text, style='primary', parent=None):
        super().__init__(text, parent)
        self.style_type = style
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(40)
        self.update_style()
    
    def update_style(self):
        if self.style_type == 'primary':
            color = PRIMARY
            hover = PRIMARY_LIGHT
        elif self.style_type == 'success':
            color = SECONDARY
            hover = '#059669'
        elif self.style_type == 'danger':
            color = DANGER
            hover = '#DC2626'
        else:
            color = PRIMARY
            hover = PRIMARY_LIGHT
        
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: 600;
                font-family: 'Segoe UI', Arial;
            }}
            QPushButton:hover {{
                background-color: {hover};
            }}
            QPushButton:pressed {{
                background-color: {hover};
            }}
            QPushButton:disabled {{
                background-color: #D1D5DB;
                color: #9CA3AF;
            }}
        """)


class LoginWindow(QWidget):
    """Clean and simple login window"""
    def __init__(self):
        super().__init__()
        self.token = None
        self.user = None
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle('Login - Chemical Equipment Visualizer')
        self.setFixedSize(400, 500)
        
        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        self.setLayout(layout)
        
        # Logo section
        logo_label = QLabel('🧪')
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setStyleSheet('font-size: 64px;')
        layout.addWidget(logo_label)
        
        # Title
        title = QLabel('Welcome Back')
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(f'font-size: 24px; font-weight: bold; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        layout.addWidget(title)
        
        subtitle = QLabel('Sign in to continue')
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet(f'font-size: 14px; color: {TEXT_SECONDARY}; font-family: Segoe UI;')
        layout.addWidget(subtitle)
        
        layout.addSpacing(20)
        
        # Username
        username_label = QLabel('Username')
        username_label.setStyleSheet(f'font-size: 14px; font-weight: 600; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText('Enter your username')
        self.username_input.setMinimumHeight(40)
        self.username_input.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid {BORDER};
                border-radius: 6px;
                padding: 8px 12px;
                font-size: 14px;
                background: white;
                font-family: 'Segoe UI', Arial;
            }}
            QLineEdit:focus {{
                border-color: {PRIMARY};
            }}
        """)
        layout.addWidget(self.username_input)
        
        # Password
        password_label = QLabel('Password')
        password_label.setStyleSheet(f'font-size: 14px; font-weight: 600; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Enter your password')
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(40)
        self.password_input.returnPressed.connect(self.login)
        self.password_input.setStyleSheet(f"""
            QLineEdit {{
                border: 2px solid {BORDER};
                border-radius: 6px;
                padding: 8px 12px;
                font-size: 14px;
                background: white;
                font-family: 'Segoe UI', Arial;
            }}
            QLineEdit:focus {{
                border-color: {PRIMARY};
            }}
        """)
        layout.addWidget(self.password_input)
        
        # Error label
        self.error_label = QLabel()
        self.error_label.setWordWrap(True)
        self.error_label.setStyleSheet(f"""
            background-color: #FEE2E2;
            color: #991B1B;
            padding: 10px;
            border-radius: 6px;
            font-size: 13px;
            font-family: 'Segoe UI', Arial;
        """)
        self.error_label.hide()
        layout.addWidget(self.error_label)
        
        layout.addSpacing(10)
        
        # Login button
        self.login_btn = RoundedButton('Sign In', 'primary')
        self.login_btn.clicked.connect(self.login)
        layout.addWidget(self.login_btn)
        
        # Register button
        self.register_btn = RoundedButton('Create Account', 'success')
        self.register_btn.clicked.connect(self.register)
        layout.addWidget(self.register_btn)
        
        layout.addStretch()
        
        # Set background
        self.setStyleSheet(f'background-color: {BG_LIGHT};')
    
    def show_error(self, message):
        self.error_label.setText(f'⚠️  {message}')
        self.error_label.show()
        QTimer.singleShot(5000, self.error_label.hide)
    
    def login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            self.show_error('Please enter username and password')
            return
        
        self.login_btn.setEnabled(False)
        self.login_btn.setText('Signing in...')
        
        try:
            response = requests.post(
                f'{API_URL}/auth/login/',
                json={'username': username, 'password': password},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                self.token = data['token']
                self.user = data['user']
                self.open_main_window()
            else:
                self.show_error('Invalid username or password')
        except requests.exceptions.ConnectionError:
            self.show_error('Cannot connect to server (localhost:8000)')
        except Exception as e:
            self.show_error(f'Error: {str(e)}')
        finally:
            self.login_btn.setEnabled(True)
            self.login_btn.setText('Sign In')
    
    def register(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            self.show_error('Please enter username and password')
            return
        
        if len(password) < 8:
            self.show_error('Password must be at least 8 characters')
            return
        
        self.register_btn.setEnabled(False)
        self.register_btn.setText('Creating...')
        
        try:
            response = requests.post(
                f'{API_URL}/auth/register/',
                json={
                    'username': username,
                    'password': password,
                    'password_confirm': password,
                    'email': f'{username}@example.com'
                },
                timeout=10
            )
            
            if response.status_code == 201:
                data = response.json()
                self.token = data['token']
                self.user = data['user']
                self.open_main_window()
            else:
                error_data = response.json()
                error_msg = error_data.get('error', 'Registration failed')
                self.show_error(error_msg)
        except requests.exceptions.ConnectionError:
            self.show_error('Cannot connect to server (localhost:8000)')
        except Exception as e:
            self.show_error(f'Error: {str(e)}')
        finally:
            self.register_btn.setEnabled(False)
            self.register_btn.setText('Create Account')
    
    def open_main_window(self):
        self.main_window = MainWindow(self.token, self.user)
        self.main_window.show()
        self.close()


class MainWindow(QMainWindow):
    """Clean main window with proper scrolling"""
    def __init__(self, token, user):
        super().__init__()
        self.token = token
        self.user = user
        self.current_dataset = None
        self.selected_file = None
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle('Chemical Equipment Visualizer')
        
        # Get screen size and set window to 90% of screen
        screen = QApplication.desktop().screenGeometry()
        width = int(screen.width() * 0.9)
        height = int(screen.height() * 0.9)
        self.setGeometry(
            int((screen.width() - width) / 2),
            int((screen.height() - height) / 2),
            width,
            height
        )
        
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        central.setLayout(main_layout)
        
        # Header
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Content area with navigation
        content = QWidget()
        content_layout = QHBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        content.setLayout(content_layout)
        
        # Left sidebar
        sidebar = self.create_sidebar()
        content_layout.addWidget(sidebar)
        
        # Right content area (scrollable)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setStyleSheet('QScrollArea { border: none; }')
        
        self.content_stack = QStackedWidget()
        self.content_stack.addWidget(self.create_upload_page())
        self.content_stack.addWidget(self.create_table_page())
        self.content_stack.addWidget(self.create_charts_page())
        self.content_stack.addWidget(self.create_history_page())
        
        scroll.setWidget(self.content_stack)
        content_layout.addWidget(scroll, 1)
        
        main_layout.addWidget(content, 1)
        
        # Set background
        self.setStyleSheet(f'background-color: {BG_LIGHT};')
        
        # Load initial data
        self.load_history()
    
    def create_header(self):
        """Create top header bar"""
        header = QWidget()
        header.setFixedHeight(60)
        header.setStyleSheet(f'background-color: {BG_WHITE}; border-bottom: 1px solid {BORDER};')
        
        layout = QHBoxLayout()
        layout.setContentsMargins(20, 0, 20, 0)
        header.setLayout(layout)
        
        # Logo and title
        logo = QLabel('🧪  Chemical Equipment Visualizer')
        logo.setStyleSheet(f'font-size: 18px; font-weight: bold; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        layout.addWidget(logo)
        
        layout.addStretch()
        
        # User info
        user_label = QLabel(f'👤  {self.user["username"]}')
        user_label.setStyleSheet(f'font-size: 14px; color: {TEXT_SECONDARY}; padding: 8px 16px; background: {BG_LIGHT}; border-radius: 20px; font-family: Segoe UI;')
        layout.addWidget(user_label)
        
        # Logout button
        logout_btn = RoundedButton('Logout', 'danger')
        logout_btn.setMaximumWidth(100)
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)
        
        return header
    
    def create_sidebar(self):
        """Create left navigation sidebar"""
        sidebar = QWidget()
        sidebar.setFixedWidth(240)
        sidebar.setStyleSheet(f'background-color: {BG_WHITE}; border-right: 1px solid {BORDER};')
        
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 20, 10, 20)
        layout.setSpacing(5)
        sidebar.setLayout(layout)
        
        # Navigation buttons
        self.nav_buttons = []
        nav_items = [
            ('📤  Upload CSV', 0),
            ('📊  Data Table', 1),
            ('📈  Analytics', 2),
            ('📚  History', 3),
        ]
        
        for text, index in nav_items:
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.setMinimumHeight(45)
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked, i=index: self.switch_page(i))
            btn.setStyleSheet(f"""
                QPushButton {{
                    text-align: left;
                    padding-left: 20px;
                    border: none;
                    border-radius: 6px;
                    font-size: 14px;
                    font-weight: 500;
                    color: {TEXT_SECONDARY};
                    background: transparent;
                    font-family: 'Segoe UI', Arial;
                }}
                QPushButton:hover {{
                    background-color: {BG_LIGHT};
                    color: {TEXT_PRIMARY};
                }}
                QPushButton:checked {{
                    background-color: {PRIMARY};
                    color: white;
                    font-weight: 600;
                }}
            """)
            layout.addWidget(btn)
            self.nav_buttons.append(btn)
        
        layout.addStretch()
        
        # Set first active
        self.nav_buttons[0].setChecked(True)
        
        return sidebar
    
    def switch_page(self, index):
        """Switch between pages"""
        self.content_stack.setCurrentIndex(index)
        for i, btn in enumerate(self.nav_buttons):
            btn.setChecked(i == index)
    
    def create_upload_page(self):
        """Create upload page with scrolling"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        page.setLayout(layout)
        
        # Title
        title = QLabel('Upload CSV File')
        title.setStyleSheet(f'font-size: 24px; font-weight: bold; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        layout.addWidget(title)
        
        subtitle = QLabel('Upload a CSV file with equipment data: Name, Type, Flowrate, Pressure, Temperature')
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet(f'font-size: 14px; color: {TEXT_SECONDARY}; font-family: Segoe UI;')
        layout.addWidget(subtitle)
        
        layout.addSpacing(20)
        
        # Upload card
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {BG_WHITE};
                border: 1px solid {BORDER};
                border-radius: 8px;
            }}
        """)
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(30, 30, 30, 30)
        card_layout.setSpacing(20)
        card.setLayout(card_layout)
        
        # Drop zone
        drop_zone = QFrame()
        drop_zone.setMinimumHeight(200)
        drop_zone.setStyleSheet(f"""
            QFrame {{
                border: 2px dashed {BORDER};
                border-radius: 8px;
                background-color: {BG_LIGHT};
            }}
        """)
        
        drop_layout = QVBoxLayout()
        drop_layout.setAlignment(Qt.AlignCenter)
        drop_layout.setSpacing(15)
        drop_zone.setLayout(drop_layout)
        
        icon = QLabel('📁')
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet('font-size: 48px;')
        drop_layout.addWidget(icon)
        
        self.file_label = QLabel('No file selected')
        self.file_label.setAlignment(Qt.AlignCenter)
        self.file_label.setStyleSheet(f'font-size: 14px; color: {TEXT_SECONDARY}; font-family: Segoe UI;')
        drop_layout.addWidget(self.file_label)
        
        browse_btn = RoundedButton('Browse Files', 'primary')
        browse_btn.setMaximumWidth(150)
        browse_btn.clicked.connect(self.select_file)
        drop_layout.addWidget(browse_btn, 0, Qt.AlignCenter)
        
        card_layout.addWidget(drop_zone)
        
        # Progress bar
        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setMaximumHeight(4)
        self.progress.setStyleSheet(f"""
            QProgressBar {{
                border: none;
                background-color: {BORDER};
                border-radius: 2px;
            }}
            QProgressBar::chunk {{
                background-color: {PRIMARY};
                border-radius: 2px;
            }}
        """)
        self.progress.hide()
        card_layout.addWidget(self.progress)
        
        # Status message
        self.upload_status = QLabel()
        self.upload_status.setWordWrap(True)
        self.upload_status.setStyleSheet('font-size: 14px; font-family: Segoe UI;')
        self.upload_status.hide()
        card_layout.addWidget(self.upload_status)
        
        # Upload button
        self.upload_btn = RoundedButton('Upload File', 'success')
        self.upload_btn.clicked.connect(self.upload_file)
        self.upload_btn.setEnabled(False)
        card_layout.addWidget(self.upload_btn)
        
        layout.addWidget(card)
        
        # CSV format example
        example_card = QFrame()
        example_card.setStyleSheet(f"""
            QFrame {{
                background-color: {BG_WHITE};
                border: 1px solid {BORDER};
                border-radius: 8px;
            }}
        """)
        example_layout = QVBoxLayout()
        example_layout.setContentsMargins(30, 20, 30, 20)
        example_layout.setSpacing(15)
        example_card.setLayout(example_layout)
        
        example_title = QLabel('CSV Format Example')
        example_title.setStyleSheet(f'font-size: 16px; font-weight: 600; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        example_layout.addWidget(example_title)
        
        example_text = QTextEdit()
        example_text.setPlainText(
            'Equipment Name,Type,Flowrate,Pressure,Temperature\n'
            'Pump A1,Pump,150.5,45.2,65.0\n'
            'Valve B2,Valve,200.0,50.1,70.5\n'
            'Reactor C3,Reactor,180.3,55.8,80.2'
        )
        example_text.setReadOnly(True)
        example_text.setMaximumHeight(120)
        example_text.setStyleSheet("""
            QTextEdit {
                background-color: #1E293B;
                color: #10B981;
                border: none;
                border-radius: 6px;
                padding: 15px;
                font-family: 'Courier New', monospace;
                font-size: 12px;
            }
        """)
        example_layout.addWidget(example_text)
        
        layout.addWidget(example_card)
        layout.addStretch()
        
        return page
    
    def create_table_page(self):
        """Create data table page with scrolling"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        page.setLayout(layout)
        
        # Title
        title = QLabel('Equipment Data')
        title.setStyleSheet(f'font-size: 24px; font-weight: bold; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        layout.addWidget(title)
        
        # Stats row
        stats_widget = QWidget()
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(15)
        stats_widget.setLayout(stats_layout)
        
        self.stat_value_labels = []
        stats_data = [
            ('Total', '0', '📦', PRIMARY),
            ('Flowrate', '0.00', '💨', SECONDARY),
            ('Pressure', '0.00', '🔧', ACCENT),
            ('Temperature', '0.00', '🌡️', DANGER),
        ]
        
        for title_text, value, icon, color in stats_data:
            card, value_label = self.create_stat_card(title_text, value, icon, color)
            stats_layout.addWidget(card)
            self.stat_value_labels.append(value_label)
        
        layout.addWidget(stats_widget)
        
        # Table card
        table_card = QFrame()
        table_card.setStyleSheet(f"""
            QFrame {{
                background-color: {BG_WHITE};
                border: 1px solid {BORDER};
                border-radius: 8px;
            }}
        """)
        table_layout = QVBoxLayout()
        table_layout.setContentsMargins(20, 20, 20, 20)
        table_layout.setSpacing(15)
        table_card.setLayout(table_layout)
        
        # Table header
        header_layout = QHBoxLayout()
        
        table_title = QLabel('Equipment List')
        table_title.setStyleSheet(f'font-size: 16px; font-weight: 600; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        header_layout.addWidget(table_title)
        
        header_layout.addStretch()
        
        pdf_btn = RoundedButton('📄 Export PDF', 'primary')
        pdf_btn.setMaximumWidth(150)
        pdf_btn.clicked.connect(self.download_pdf)
        header_layout.addWidget(pdf_btn)
        
        table_layout.addLayout(header_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['Name', 'Type', 'Flowrate', 'Pressure', 'Temperature'])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setMinimumHeight(400)
        self.table.setStyleSheet(f"""
            QTableWidget {{
                border: none;
                gridline-color: {BORDER};
                background-color: white;
                font-family: 'Segoe UI', Arial;
                font-size: 13px;
            }}
            QTableWidget::item {{
                padding: 10px;
            }}
            QTableWidget::item:selected {{
                background-color: {BG_LIGHT};
                color: {TEXT_PRIMARY};
            }}
            QHeaderView::section {{
                background-color: {BG_LIGHT};
                padding: 10px;
                border: none;
                border-bottom: 2px solid {PRIMARY};
                font-weight: 600;
                color: {TEXT_PRIMARY};
                font-family: 'Segoe UI', Arial;
            }}
        """)
        
        table_layout.addWidget(self.table)
        
        layout.addWidget(table_card)
        
        return page
    
    
    def create_stat_card(self, title, value, icon, color):
        """Create a statistics card with a unique ID for data binding"""
        card = QFrame()
        card.setMinimumSize(200, 120) 
        card.setStyleSheet(f"background-color: {color}; border-radius: 8px;")

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(20, 15, 20, 15)
        card_layout.setSpacing(5)
        card.setLayout(card_layout)
        
        icon_label = QLabel(icon)
        icon_label.setStyleSheet('font-size: 24px; color: white;')
        card_layout.addWidget(icon_label)
        
        value_label = QLabel(value)
        # IMPORTANT: This must match what update_table searches for
        value_label.setObjectName(f"stat_{title}") 
        value_label.setStyleSheet('color: white; font-size: 24px; font-weight: bold; font-family: Segoe UI;')
        card_layout.addWidget(value_label)
        
        title_label = QLabel(title)
        title_label.setStyleSheet('color: rgba(255,255,255,0.9); font-size: 12px; font-weight: 600; font-family: Segoe UI;')
        card_layout.addWidget(title_label)
        
        return card, value_label

    
    def create_charts_page(self):
        """Create analytics page with charts"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        page.setLayout(layout)
        
        # Title
        header_layout = QHBoxLayout()
        
        title = QLabel('Analytics Dashboard')
        title.setStyleSheet(f'font-size: 24px; font-weight: bold; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        refresh_btn = RoundedButton('🔄 Refresh', 'primary')
        refresh_btn.setMaximumWidth(120)
        refresh_btn.clicked.connect(self.update_charts)
        header_layout.addWidget(refresh_btn)
        
        layout.addLayout(header_layout)
        
        # Chart card
        chart_card = QFrame()
        chart_card.setStyleSheet(f"""
            QFrame {{
                background-color: {BG_WHITE};
                border: 1px solid {BORDER};
                border-radius: 8px;
            }}
        """)
        chart_layout = QVBoxLayout()
        chart_layout.setContentsMargins(20, 20, 20, 20)
        chart_card.setLayout(chart_layout)
        
        # Charts
        self.figure = Figure(figsize=(12, 8), facecolor='white')
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setMinimumHeight(600)
        chart_layout.addWidget(self.canvas)
        
        layout.addWidget(chart_card)
        
        return page
    
    def create_history_page(self):
        """Create history page with scrolling list"""
        page = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        page.setLayout(layout)
        
        # Title
        header_layout = QHBoxLayout()
        
        title_layout = QVBoxLayout()
        title_layout.setSpacing(5)
        
        title = QLabel('Upload History')
        title.setStyleSheet(f'font-size: 24px; font-weight: bold; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        title_layout.addWidget(title)
        
        subtitle = QLabel('View and load your last 5 uploads')
        subtitle.setStyleSheet(f'font-size: 14px; color: {TEXT_SECONDARY}; font-family: Segoe UI;')
        title_layout.addWidget(subtitle)
        
        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        
        refresh_btn = RoundedButton('🔄 Refresh', 'primary')
        refresh_btn.setMaximumWidth(120)
        refresh_btn.clicked.connect(self.load_history)
        header_layout.addWidget(refresh_btn)
        
        layout.addLayout(header_layout)
        
        # History container
        self.history_container = QWidget()
        self.history_layout = QVBoxLayout()
        self.history_layout.setSpacing(15)
        self.history_container.setLayout(self.history_layout)
        
        layout.addWidget(self.history_container)
        layout.addStretch()
        
        return page
    
    def select_file(self):
        """Select CSV file"""
        filename, _ = QFileDialog.getOpenFileName(
            self, 'Select CSV File', '', 'CSV Files (*.csv)'
        )
        if filename:
            self.selected_file = filename
            import os
            self.file_label.setText(f'✓  {os.path.basename(filename)}')
            self.file_label.setStyleSheet(f'font-size: 14px; color: {SECONDARY}; font-weight: 600; font-family: Segoe UI;')
            self.upload_btn.setEnabled(True)
    
    def upload_file(self):
        """Upload CSV file"""
        if not self.selected_file:
            return
        
        self.upload_btn.setEnabled(False)
        self.progress.show()
        self.progress.setValue(30)
        
        try:
            with open(self.selected_file, 'rb') as f:
                files = {'file': f}
                headers = {'Authorization': f'Token {self.token}'}
                
                self.progress.setValue(60)
                response = requests.post(
                    f'{API_URL}/datasets/upload/',
                    files=files,
                    headers=headers,
                    timeout=30
                )
            
            self.progress.setValue(90)
            
            if response.status_code == 201:
                self.current_dataset = response.json()
                self.progress.setValue(100)
                
                self.upload_status.setText('✓  File uploaded successfully!')
                self.upload_status.setStyleSheet(f'color: {SECONDARY}; font-size: 14px; font-weight: 600; font-family: Segoe UI;')
                self.upload_status.show()
                
                self.update_table()
                self.update_charts()
                self.load_history()
                
                QMessageBox.information(self, 'Success', 'CSV file uploaded successfully!')
                self.switch_page(1)  # Switch to table page
            else:
                error = response.json().get('error', 'Upload failed')
                self.upload_status.setText(f'✗  {error}')
                self.upload_status.setStyleSheet(f'color: {DANGER}; font-size: 14px; font-weight: 600; font-family: Segoe UI;')
                self.upload_status.show()
        except Exception as e:
            self.upload_status.setText(f'✗  Error: {str(e)}')
            self.upload_status.setStyleSheet(f'color: {DANGER}; font-size: 14px; font-weight: 600; font-family: Segoe UI;')
            self.upload_status.show()
        finally:
            self.upload_btn.setEnabled(True)
            QTimer.singleShot(3000, self.progress.hide)

    def update_table(self):
        """Update data table and summary stat cards using keys from DatasetSerializer"""
        if not self.current_dataset:
            return
        
        # Mapping: 'Serializer_Field_Name': 'UI_Object_Name'
        # These keys match your uploaded serializers.py exactly.
        stats_mapping = {
            'total_equipment': 'stat_Total',
            'avg_flowrate': 'stat_Flowrate',
            'avg_pressure': 'stat_Pressure',
            'avg_temperature': 'stat_Temperature'
        }
        
        for key, obj_name in stats_mapping.items():
            label = self.findChild(QLabel, obj_name)
            if label:
                # Get the value from the current_dataset dictionary
                value = self.current_dataset.get(key, 0)
                
                try:
                    # Convert to float in case the API sent it as a string
                    num_value = float(value)
                    
                    if key == 'total_equipment':
                        # Total items should be a whole number
                        label.setText(str(int(num_value)))
                    else:
                        # Averages should have 2 decimal places
                        label.setText(f"{num_value:.2f}")
                except (ValueError, TypeError):
                    # Fallback if conversion fails
                    label.setText(str(value))
            else:
                print(f"Warning: UI Label '{obj_name}' not found.")
        
        # Update the Equipment Table rows
        equipment_list = self.current_dataset.get('equipment', [])
        self.table.setRowCount(len(equipment_list))
        
        for i, item in enumerate(equipment_list):
            # Fill columns: Name, Type, Flowrate, Pressure, Temperature
            # We use .get() to prevent crashes if a specific row is missing a value
            self.table.setItem(i, 0, QTableWidgetItem(str(item.get('name', 'N/A'))))
            self.table.setItem(i, 1, QTableWidgetItem(str(item.get('equipment_type', 'N/A'))))
            
            # Formatting numbers for the table
            f_rate = item.get('flowrate', 0)
            press = item.get('pressure', 0)
            temp = item.get('temperature', 0)
            
            self.table.setItem(i, 2, QTableWidgetItem(f"{float(f_rate):.2f}"))
            self.table.setItem(i, 3, QTableWidgetItem(f"{float(press):.2f}"))
            self.table.setItem(i, 4, QTableWidgetItem(f"{float(temp):.2f}"))
        
        # Smooth UX: Resize table columns to fit the new data
        self.table.resizeColumnsToContents()

    def update_charts(self):
        """Update analytics charts"""
        if not self.current_dataset or not self.current_dataset.get('equipment'):
            return
        
        self.figure.clear()
        equipment = self.current_dataset['equipment']
        
        # Create subplots
        ax1 = self.figure.add_subplot(2, 2, 1)
        ax2 = self.figure.add_subplot(2, 2, 2)
        ax3 = self.figure.add_subplot(2, 2, 3)
        ax4 = self.figure.add_subplot(2, 2, 4)
        
        # Pie chart - Equipment distribution
        types = [item['equipment_type'] for item in equipment]
        type_counts = Counter(types)
        colors = ['#4F46E5', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#06B6D4']
        ax1.pie(type_counts.values(), labels=type_counts.keys(), autopct='%1.1f%%',
                colors=colors, startangle=90)
        ax1.set_title('Equipment Type Distribution', fontsize=12, fontweight='bold', pad=15)
        
        # Bar chart - Parameter comparison
        names = [item['name'] for item in equipment]
        flowrates = [item['flowrate'] for item in equipment]
        pressures = [item['pressure'] for item in equipment]
        temps = [item['temperature'] for item in equipment]
        
        x = range(len(names))
        width = 0.25
        
        ax2.bar([i - width for i in x], flowrates, width, label='Flowrate', color='#4F46E5')
        ax2.bar(x, pressures, width, label='Pressure', color='#10B981')
        ax2.bar([i + width for i in x], temps, width, label='Temperature', color='#F59E0B')
        ax2.set_xticks(x)
        ax2.set_xticklabels(names, rotation=45, ha='right', fontsize=8)
        ax2.set_title('Parameter Comparison', fontsize=12, fontweight='bold', pad=15)
        ax2.legend(fontsize=9)
        ax2.grid(True, alpha=0.2)
        
        # Line chart - Flowrate trend
        ax3.plot(names, flowrates, marker='o', linewidth=2, markersize=6,
                color='#4F46E5', label='Flowrate')
        ax3.set_xticklabels(names, rotation=45, ha='right', fontsize=8)
        ax3.set_title('Flowrate Trend', fontsize=12, fontweight='bold', pad=15)
        ax3.legend(fontsize=9)
        ax3.grid(True, alpha=0.2)
        
        # Scatter - Temperature vs Pressure
        ax4.scatter(pressures, temps, alpha=0.6, s=100, color='#10B981',
                   edgecolors='#059669', linewidth=2)
        ax4.set_xlabel('Pressure', fontweight='bold', fontsize=10)
        ax4.set_ylabel('Temperature', fontweight='bold', fontsize=10)
        ax4.set_title('Temperature vs Pressure', fontsize=12, fontweight='bold', pad=15)
        ax4.grid(True, alpha=0.2)
        
        self.figure.tight_layout(pad=2.5)
        self.canvas.draw()
    
    def load_history(self):
        """Load upload history"""
        try:
            headers = {'Authorization': f'Token {self.token}'}
            response = requests.get(f'{API_URL}/datasets/', headers=headers, timeout=10)
            
            if response.status_code == 200:
                datasets = response.json()
                
                # Clear existing items
                for i in reversed(range(self.history_layout.count())):
                    widget = self.history_layout.itemAt(i).widget()
                    if widget:
                        widget.setParent(None)
                
                if not datasets:
                    empty = QLabel('No uploads yet. Upload your first CSV file!')
                    empty.setAlignment(Qt.AlignCenter)
                    empty.setStyleSheet(f'font-size: 14px; color: {TEXT_SECONDARY}; padding: 40px; font-family: Segoe UI;')
                    self.history_layout.addWidget(empty)
                else:
                    for dataset in datasets:
                        card = self.create_history_card(dataset)
                        self.history_layout.addWidget(card)
        except Exception as e:
            print(f'Error loading history: {e}')
    
    def create_history_card(self, dataset):
        """Create history item card"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {BG_WHITE};
                border: 1px solid {BORDER};
                border-radius: 8px;
            }}
            QFrame:hover {{
                border-color: {PRIMARY};
            }}
        """)
        
        layout = QHBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        card.setLayout(layout)
        
        # Icon
        icon = QLabel('📄')
        icon.setStyleSheet('font-size: 32px;')
        icon.setFixedWidth(40)
        layout.addWidget(icon)
        
        # Info
        info_layout = QVBoxLayout()
        info_layout.setSpacing(5)
        
        filename = QLabel(dataset['filename'])
        filename.setStyleSheet(f'font-size: 15px; font-weight: 600; color: {TEXT_PRIMARY}; font-family: Segoe UI;')
        info_layout.addWidget(filename)
        
        date_user = QLabel(f"📅 {dataset['uploaded_at'][:10]}  •  👤 {dataset['uploaded_by_username']}")
        date_user.setStyleSheet(f'font-size: 12px; color: {TEXT_SECONDARY}; font-family: Segoe UI;')
        info_layout.addWidget(date_user)
        
        stats = QLabel(f"📊 {dataset['total_equipment']} items  •  💨 {dataset['avg_flowrate']:.1f}  •  🔧 {dataset['avg_pressure']:.1f}  •  🌡️ {dataset['avg_temperature']:.1f}")
        stats.setStyleSheet(f'font-size: 12px; color: {TEXT_SECONDARY}; font-family: Segoe UI;')
        info_layout.addWidget(stats)
        
        layout.addLayout(info_layout, 1)
        
        # Load button
        load_btn = RoundedButton('View Details', 'primary')
        load_btn.setMaximumWidth(130)
        load_btn.clicked.connect(lambda: self.load_dataset(dataset['id']))
        layout.addWidget(load_btn)
        
        return card
    
    def load_dataset(self, dataset_id):
        """Load dataset from history"""
        try:
            headers = {'Authorization': f'Token {self.token}'}
            response = requests.get(f'{API_URL}/datasets/{dataset_id}/', headers=headers, timeout=10)
            
            if response.status_code == 200:
                self.current_dataset = response.json()
                self.update_table()
                self.update_charts()
                self.switch_page(1)  # Switch to table page
                QMessageBox.information(self, 'Success', 'Dataset loaded successfully!')
            else:
                QMessageBox.warning(self, 'Error', f'Failed to load dataset (Status: {response.status_code})')
        except Exception as e:
            QMessageBox.warning(self, 'Error', f'Failed to load dataset: {str(e)}')
    
    def download_pdf(self):
        """Download PDF report"""
        if not self.current_dataset:
            QMessageBox.warning(self, 'Warning', 'Please upload or load a dataset first.')
            return
        
        try:
            headers = {'Authorization': f'Token {self.token}'}
            response = requests.get(
                f'{API_URL}/datasets/{self.current_dataset["id"]}/generate_pdf/',
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                filename, _ = QFileDialog.getSaveFileName(
                    self, 'Save PDF Report',
                    f'{self.current_dataset["filename"]}_report.pdf',
                    'PDF Files (*.pdf)'
                )
                
                if filename:
                    with open(filename, 'wb') as f:
                        f.write(response.content)
                    QMessageBox.information(self, 'Success', f'PDF report saved successfully!\n\n{filename}')
            else:
                QMessageBox.warning(self, 'Error', 'Failed to generate PDF report')
        except Exception as e:
            QMessageBox.warning(self, 'Error', f'Error downloading PDF: {str(e)}')
    
    def logout(self):
        """Logout user"""
        reply = QMessageBox.question(
            self, 'Logout',
            'Are you sure you want to logout?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.close()
            self.login_window = LoginWindow()
            self.login_window.show()


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Set application info
    app.setApplicationName('Chemical Equipment Visualizer')
    app.setOrganizationName('Chemical Equipment Inc.')
    
    # Show login window
    login = LoginWindow()
    login.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()