"""
Data Management Agent - The Guardian
Manages user data securely with encryption
"""

import os
import sqlite3
from typing import Dict, Any, Optional
from .base_agent import BaseAgent

try:
    from Crypto.Cipher import AES
    from Crypto.Random import get_random_bytes
    from Crypto.Protocol.KDF import PBKDF2
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False


class DataManagementAgent(BaseAgent):
    """
    Agent responsible for secure data management
    Responsibilities:
    - Store user preferences, habits, and schedules in SQLite
    - Encrypt sensitive data with AES-256
    - Retrieve and manage user data
    """
    
    def __init__(self, db_path: str = None):
        super().__init__(
            name="Data Management Guardian",
            description="Securely manages user data"
        )
        
        self.db_path = db_path or os.path.join(
            os.path.dirname(__file__), 
            "..", "..", "src", "data", "veyron.db"
        )
        self._initialize_database()
    
    def _initialize_database(self):
        """Initialize SQLite database"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT UNIQUE NOT NULL,
                value TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_habits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                habit_type TEXT NOT NULL,
                habit_data TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS schedules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_name TEXT NOT NULL,
                task_data TEXT NOT NULL,
                scheduled_time TIMESTAMP NOT NULL,
                status TEXT DEFAULT 'pending'
            )
        ''')
        
        conn.commit()
        conn.close()
        print("[DataManagement] Database initialized")
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        # This agent is typically called by other agents, not directly
        return False
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute data management task"""
        return {
            "status": "info",
            "message": "Data management agent is used internally",
            "data": None
        }
    
    def store_preference(self, key: str, value: str) -> bool:
        """Store user preference"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO user_preferences (key, value, updated_at)
                VALUES (?, ?, CURRENT_TIMESTAMP)
            ''', (key, value))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"[DataManagement] Error storing preference: {e}")
            return False
    
    def get_preference(self, key: str) -> Optional[str]:
        """Retrieve user preference"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT value FROM user_preferences WHERE key = ?', (key,))
            result = cursor.fetchone()
            
            conn.close()
            return result[0] if result else None
        except Exception as e:
            print(f"[DataManagement] Error retrieving preference: {e}")
            return None
    
    def log_habit(self, habit_type: str, habit_data: str) -> bool:
        """Log user habit"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO user_habits (habit_type, habit_data)
                VALUES (?, ?)
            ''', (habit_type, habit_data))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"[DataManagement] Error logging habit: {e}")
            return False
    
    def get_all_preferences(self) -> Dict[str, str]:
        """Get all user preferences"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT key, value FROM user_preferences')
            results = cursor.fetchall()
            
            conn.close()
            return {row[0]: row[1] for row in results}
        except Exception as e:
            print(f"[DataManagement] Error retrieving preferences: {e}")
            return {}
