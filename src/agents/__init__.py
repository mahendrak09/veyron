"""
VEYRON Agents Package
Contains all specialist agents for the multi-agent system
"""

from .base_agent import BaseAgent
from .master_router import MasterRouter
from .system_command_agent import SystemCommandAgent
from .emotional_agent import EmotionalAgent
from .web_search_agent import WebSearchAgent
from .automation_agent import AutomationAgent
from .notification_agent import NotificationAgent
from .data_management_agent import DataManagementAgent
from .system_monitoring_agent import SystemMonitoringAgent
from .email_agent import EmailAgent
from .personalization_agent import PersonalizationAgent

__all__ = [
    'BaseAgent',
    'MasterRouter',
    'SystemCommandAgent',
    'EmotionalAgent',
    'WebSearchAgent',
    'AutomationAgent',
    'NotificationAgent',
    'DataManagementAgent',
    'SystemMonitoringAgent',
    'EmailAgent',
    'PersonalizationAgent'
]
