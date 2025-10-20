"""
Personalization and Training Agent - The Mentor
Learns from user behavior to personalize VEYRON
"""

from typing import Dict, Any
from .base_agent import BaseAgent
from .data_management_agent import DataManagementAgent


class PersonalizationAgent(BaseAgent):
    """
    Agent responsible for personalization and learning
    Responsibilities:
    - Continuous learning from user behavior
    - Training other agents based on user preferences
    - Adapting conversation methods
    """
    
    def __init__(self, data_agent: DataManagementAgent):
        super().__init__(
            name="Personalization Mentor",
            description="Makes VEYRON hyper-personalized through continuous learning"
        )
        self.data_agent = data_agent
        self.user_profile = {}
        self._load_user_profile()
    
    def _load_user_profile(self):
        """Load user profile from database"""
        if self.data_agent:
            self.user_profile = self.data_agent.get_all_preferences()
            print(f"[Personalization] Loaded {len(self.user_profile)} user preferences")
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        # This agent typically works in background, not handling direct tasks
        return False
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute personalization task"""
        return {
            "status": "info",
            "message": "Personalization agent works in background",
            "data": {"profile_size": len(self.user_profile)}
        }
    
    def learn_from_interaction(self, interaction: Dict[str, Any]):
        """Learn from user interaction"""
        # Extract patterns from interaction
        user_input = interaction.get("input", "")
        response = interaction.get("response", "")
        
        # Log the interaction as a habit
        if self.data_agent:
            self.data_agent.log_habit(
                "interaction",
                f"input: {user_input}, response: {response}"
            )
    
    def update_preference(self, key: str, value: str):
        """Update user preference"""
        self.user_profile[key] = value
        if self.data_agent:
            self.data_agent.store_preference(key, value)
    
    def get_user_preference(self, key: str, default: Any = None) -> Any:
        """Get user preference"""
        return self.user_profile.get(key, default)
    
    def get_conversation_style(self) -> str:
        """Get preferred conversation style"""
        return self.user_profile.get("conversation_style", "friendly")
    
    def get_user_habits(self) -> Dict[str, Any]:
        """Get analyzed user habits"""
        # In real implementation, would analyze habit data
        return {
            "active_hours": self.user_profile.get("active_hours", "9-17"),
            "preferred_tone": self.user_profile.get("preferred_tone", "professional"),
            "common_tasks": self.user_profile.get("common_tasks", "").split(",")
        }
