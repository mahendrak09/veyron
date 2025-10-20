"""
Notification Watcher Agent
Monitors and manages notifications
"""

from typing import Dict, Any
from .base_agent import BaseAgent


class NotificationAgent(BaseAgent):
    """
    Agent responsible for notification management
    Responsibilities:
    - Reading mobile notifications via Phone Link
    - Desktop app and system alerts
    """
    
    def __init__(self):
        super().__init__(
            name="Notification Watcher",
            description="Manages all digital notifications"
        )
        self.notifications = []
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        text = task.get("text", "").lower()
        return "notification" in text or "alert" in text or "message" in text
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute notification task"""
        return {
            "status": "success",
            "message": f"Monitoring {len(self.notifications)} notifications",
            "data": {"notifications": self.notifications}
        }
    
    def add_notification(self, notification: Dict[str, Any]):
        """Add a notification to the queue"""
        self.notifications.append(notification)
    
    def get_notifications(self) -> list:
        """Get all notifications"""
        return self.notifications
    
    def clear_notifications(self):
        """Clear all notifications"""
        self.notifications.clear()
