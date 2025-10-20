"""
Master Router - Central Nervous System of VEYRON
Routes user requests to appropriate specialist agents
"""

import re
from typing import Dict, Any, List, Optional
from .base_agent import BaseAgent


class MasterRouter:
    """
    Master Router manages all specialist agents and routes tasks
    Acts as the central nervous system of VEYRON
    """
    
    def __init__(self):
        """Initialize the Master Router"""
        self.agents: List[BaseAgent] = []
        
    def register_agent(self, agent: BaseAgent):
        """
        Register a specialist agent with the router
        
        Args:
            agent: Agent instance to register
        """
        self.agents.append(agent)
        print(f"[Router] Registered agent: {agent.name}")
        
    def route_task(self, user_input: str, context: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Route user input to appropriate agent(s)
        
        Args:
            user_input: User's command or query
            context: Optional context information
            
        Returns:
            Result dictionary from agent execution
        """
        # Create task dictionary
        task = {
            "text": user_input,
            "intent": self._detect_intent(user_input),
            "context": context or {}
        }
        
        # Find suitable agent
        for agent in self.agents:
            if agent.enabled and agent.can_handle(task):
                print(f"[Router] Routing to agent: {agent.name}")
                return agent.execute(task)
        
        # No agent could handle the task
        return {
            "status": "error",
            "message": "No agent available to handle this request",
            "data": None
        }
    
    def _detect_intent(self, text: str) -> str:
        """
        Detect the intent from user input
        
        Args:
            text: User input text
            
        Returns:
            Detected intent
        """
        text_lower = text.lower()
        
        # System commands
        if any(word in text_lower for word in ["open", "close", "start", "launch", "shutdown", "restart"]):
            return "system_command"
        
        # File operations
        if any(word in text_lower for word in ["file", "folder", "copy", "move", "delete", "create"]):
            return "file_operation"
        
        # Email related
        if any(word in text_lower for word in ["email", "mail", "inbox"]):
            return "email"
        
        # Search/information
        if any(word in text_lower for word in ["search", "find", "what is", "who is", "tell me"]):
            return "search"
        
        # Automation
        if any(word in text_lower for word in ["schedule", "remind", "automate"]):
            return "automation"
        
        # System monitoring
        if any(word in text_lower for word in ["cpu", "ram", "memory", "performance", "system status"]):
            return "monitoring"
        
        # Emotional/conversational
        if any(word in text_lower for word in ["how are you", "feel", "mood", "tired", "break"]):
            return "emotional"
        
        # Default to conversation
        return "conversation"
    
    def get_registered_agents(self) -> List[Dict[str, str]]:
        """Get information about all registered agents"""
        return [agent.get_info() for agent in self.agents]
