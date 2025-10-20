"""
Base Agent Class for VEYRON Multi-Agent System
All specialist agents inherit from this base class
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional


class BaseAgent(ABC):
    """Base class for all VEYRON agents"""
    
    def __init__(self, name: str, description: str):
        """
        Initialize base agent
        
        Args:
            name: Agent name
            description: Agent description/purpose
        """
        self.name = name
        self.description = description
        self.enabled = True
        
    @abstractmethod
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """
        Determine if this agent can handle the given task
        
        Args:
            task: Task dictionary containing intent, text, context
            
        Returns:
            True if agent can handle this task
        """
        pass
    
    @abstractmethod
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the task
        
        Args:
            task: Task dictionary
            
        Returns:
            Result dictionary with status, message, data
        """
        pass
    
    def get_info(self) -> Dict[str, str]:
        """Get agent information"""
        return {
            "name": self.name,
            "description": self.description,
            "enabled": self.enabled
        }
