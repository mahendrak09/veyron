"""
Email Checking Agent - The Messenger
Manages email access and summarization
"""

from typing import Dict, Any
from .base_agent import BaseAgent


class EmailAgent(BaseAgent):
    """
    Agent responsible for email management
    Responsibilities:
    - Access email safely
    - Summarize new emails
    - Provide sender, subject, and main content summary
    """
    
    def __init__(self):
        super().__init__(
            name="Email Checking Messenger",
            description="Manages email access and summarization"
        )
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        intent = task.get("intent", "")
        return intent == "email"
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute email task"""
        text = task.get("text", "").lower()
        
        if "check" in text or "new" in text:
            return self._check_emails()
        
        if "summarize" in text:
            return self._summarize_emails()
        
        return {
            "status": "info",
            "message": "Email functionality requires email client integration",
            "data": None
        }
    
    def _check_emails(self) -> Dict[str, Any]:
        """Check for new emails"""
        # This is a placeholder - real implementation would integrate with email client
        return {
            "status": "success",
            "message": "Email checking requires email client configuration",
            "data": {
                "new_emails": 0,
                "requires_setup": True
            }
        }
    
    def _summarize_emails(self) -> Dict[str, Any]:
        """Summarize recent emails"""
        return {
            "status": "info",
            "message": "Email summarization requires email client access",
            "data": None
        }
