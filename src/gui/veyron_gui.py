"""
VEYRON GUI - Presentation Layer
Simple chat interface for VEYRON
"""

import sys
from typing import Optional

try:
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout,
        QTextEdit, QLineEdit, QPushButton, QLabel
    )
    from PyQt6.QtCore import Qt, QThread, pyqtSignal
    from PyQt6.QtGui import QFont
    PYQT_AVAILABLE = True
except ImportError:
    PYQT_AVAILABLE = False
    print("PyQt6 not available. GUI will not be functional.")


if PYQT_AVAILABLE:
    class VeyronGUI(QMainWindow):
        """Main GUI window for VEYRON"""
        
        def __init__(self, veyron_core):
            super().__init__()
            self.veyron = veyron_core
            self.init_ui()
        
        def init_ui(self):
            """Initialize the user interface"""
            self.setWindowTitle("VEYRON - Your Digital Companion")
            self.setGeometry(100, 100, 800, 600)
            
            # Central widget
            central_widget = QWidget()
            self.setCentralWidget(central_widget)
            
            # Layout
            layout = QVBoxLayout()
            central_widget.setLayout(layout)
            
            # Title
            title = QLabel("VEYRON")
            title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
            title.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(title)
            
            # Subtitle
            subtitle = QLabel("Your Digital Companion")
            subtitle.setFont(QFont("Arial", 12))
            subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(subtitle)
            
            # Chat display
            self.chat_display = QTextEdit()
            self.chat_display.setReadOnly(True)
            self.chat_display.setFont(QFont("Courier", 10))
            layout.addWidget(self.chat_display)
            
            # Input field
            self.input_field = QLineEdit()
            self.input_field.setPlaceholderText("Type your message or command here...")
            self.input_field.returnPressed.connect(self.send_message)
            layout.addWidget(self.input_field)
            
            # Send button
            send_button = QPushButton("Send")
            send_button.clicked.connect(self.send_message)
            layout.addWidget(send_button)
            
            # Welcome message
            self.append_message("VEYRON", "Hello! I'm VEYRON, your digital companion. How can I help you today?")
        
        def send_message(self):
            """Send user message to VEYRON"""
            user_input = self.input_field.text().strip()
            if not user_input:
                return
            
            # Display user message
            self.append_message("You", user_input)
            self.input_field.clear()
            
            # Process with VEYRON
            response = self.veyron.process_input(user_input)
            
            # Display VEYRON response
            self.append_message("VEYRON", response.get("message", "I'm processing your request..."))
        
        def append_message(self, sender: str, message: str):
            """Append message to chat display"""
            self.chat_display.append(f"<b>{sender}:</b> {message}<br>")
            
            # Auto-scroll to bottom
            scrollbar = self.chat_display.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())


def create_gui(veyron_core) -> Optional[QApplication]:
    """Create and return GUI application"""
    if not PYQT_AVAILABLE:
        print("Cannot create GUI: PyQt6 not available")
        return None
    
    app = QApplication(sys.argv)
    window = VeyronGUI(veyron_core)
    window.show()
    return app
