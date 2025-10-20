"""
VEYRON Core - Main orchestrator for the multi-agent system
"""

import os
from typing import Dict, Any
from src.agents import (
    MasterRouter,
    SystemCommandAgent,
    EmotionalAgent,
    WebSearchAgent,
    AutomationAgent,
    NotificationAgent,
    DataManagementAgent,
    SystemMonitoringAgent,
    EmailAgent,
    PersonalizationAgent
)


class VeyronCore:
    """
    Main VEYRON system orchestrator
    Initializes and coordinates all agents
    """
    
    def __init__(self, api_key: str = None):
        """
        Initialize VEYRON core system
        
        Args:
            api_key: Gemini API key (optional, can use environment variable)
        """
        print("=" * 60)
        print("VEYRON - Your Digital Companion")
        print("Initializing Multi-Agent System...")
        print("=" * 60)
        
        # Initialize Master Router
        self.router = MasterRouter()
        
        # Initialize Data Management (required by other agents)
        self.data_agent = DataManagementAgent()
        
        # Initialize all specialist agents
        self._initialize_agents(api_key)
        
        print("\n" + "=" * 60)
        print("VEYRON Ready!")
        print("=" * 60 + "\n")
    
    def _initialize_agents(self, api_key: str = None):
        """Initialize and register all specialist agents"""
        
        # System Command Executor
        system_agent = SystemCommandAgent()
        self.router.register_agent(system_agent)
        
        # Emotional Companion
        emotional_agent = EmotionalAgent()
        self.router.register_agent(emotional_agent)
        
        # Web Search Oracle
        web_search_agent = WebSearchAgent(api_key=api_key)
        self.router.register_agent(web_search_agent)
        
        # Automation Automator
        automation_agent = AutomationAgent()
        self.router.register_agent(automation_agent)
        
        # Notification Watcher
        notification_agent = NotificationAgent()
        self.router.register_agent(notification_agent)
        
        # System Monitoring Sentinel
        monitoring_agent = SystemMonitoringAgent()
        self.router.register_agent(monitoring_agent)
        
        # Email Messenger
        email_agent = EmailAgent()
        self.router.register_agent(email_agent)
        
        # Personalization Mentor
        personalization_agent = PersonalizationAgent(self.data_agent)
        self.router.register_agent(personalization_agent)
        
        # Store references for direct access
        self.agents = {
            "system": system_agent,
            "emotional": emotional_agent,
            "search": web_search_agent,
            "automation": automation_agent,
            "notification": notification_agent,
            "monitoring": monitoring_agent,
            "email": email_agent,
            "personalization": personalization_agent,
            "data": self.data_agent
        }
    
    def process_input(self, user_input: str, context: Dict = None) -> Dict[str, Any]:
        """
        Process user input through the multi-agent system
        
        Args:
            user_input: User's text or voice input
            context: Optional context information
            
        Returns:
            Result dictionary with agent response
        """
        print(f"\n[User] {user_input}")
        
        # Route through master router
        result = self.router.route_task(user_input, context)
        
        print(f"[VEYRON] {result.get('message', 'Processing...')}")
        
        # Log interaction for personalization
        if self.agents["personalization"]:
            self.agents["personalization"].learn_from_interaction({
                "input": user_input,
                "response": result.get("message", "")
            })
        
        return result
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get overall system status"""
        return {
            "agents": self.router.get_registered_agents(),
            "system_health": self.agents["monitoring"].get_system_status() if self.agents["monitoring"] else {}
        }
    
    def shutdown(self):
        """Shutdown VEYRON gracefully"""
        print("\n[VEYRON] Shutting down gracefully...")
        
        # Stop automation scheduler if running
        if hasattr(self.agents["automation"], "scheduler") and self.agents["automation"].scheduler:
            self.agents["automation"].scheduler.shutdown()
        
        print("[VEYRON] Goodbye!")
