"""
System Command Executor Agent
Handles all system-level and file operations
"""

import os
import subprocess
import shutil
from typing import Dict, Any
from .base_agent import BaseAgent


class SystemCommandAgent(BaseAgent):
    """
    Agent responsible for system commands and file operations
    Responsibilities:
    - Opening/closing applications
    - File create/delete/copy/move
    - System shutdown/restart/sleep
    """
    
    def __init__(self):
        super().__init__(
            name="System Command Executor",
            description="Handles system-level commands and file operations"
        )
        
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        intent = task.get("intent", "")
        return intent in ["system_command", "file_operation"]
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute system command or file operation"""
        text = task.get("text", "").lower()
        
        # Application control
        if "open" in text or "launch" in text or "start" in text:
            return self._open_application(text)
        
        # System power control
        if "shutdown" in text:
            return self._system_power("shutdown")
        if "restart" in text:
            return self._system_power("restart")
        if "sleep" in text:
            return self._system_power("sleep")
        
        # File operations
        if "create" in text and ("file" in text or "folder" in text):
            return self._create_file(text)
        if "delete" in text:
            return self._delete_file(text)
        if "copy" in text:
            return self._copy_file(text)
        if "move" in text:
            return self._move_file(text)
        
        return {
            "status": "error",
            "message": "Could not determine specific system command",
            "data": None
        }
    
    def _open_application(self, text: str) -> Dict[str, Any]:
        """Open an application"""
        # Common applications mapping
        apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "explorer": "explorer.exe",
            "chrome": "chrome.exe",
            "firefox": "firefox.exe",
            "edge": "msedge.exe"
        }
        
        for app_name, app_cmd in apps.items():
            if app_name in text:
                try:
                    subprocess.Popen(app_cmd)
                    return {
                        "status": "success",
                        "message": f"Opened {app_name}",
                        "data": {"app": app_name}
                    }
                except Exception as e:
                    return {
                        "status": "error",
                        "message": f"Failed to open {app_name}: {str(e)}",
                        "data": None
                    }
        
        return {
            "status": "error",
            "message": "Application not recognized",
            "data": None
        }
    
    def _system_power(self, action: str) -> Dict[str, Any]:
        """Execute system power commands"""
        commands = {
            "shutdown": "shutdown /s /t 30",
            "restart": "shutdown /r /t 30",
            "sleep": "rundll32.exe powrprof.dll,SetSuspendState 0,1,0"
        }
        
        if action in commands:
            try:
                subprocess.Popen(commands[action], shell=True)
                return {
                    "status": "success",
                    "message": f"System {action} initiated",
                    "data": {"action": action}
                }
            except Exception as e:
                return {
                    "status": "error",
                    "message": f"Failed to {action}: {str(e)}",
                    "data": None
                }
        
        return {
            "status": "error",
            "message": f"Unknown power action: {action}",
            "data": None
        }
    
    def _create_file(self, text: str) -> Dict[str, Any]:
        """Create a file or folder"""
        # This is a simplified implementation
        # In real scenario, would parse filename from text
        return {
            "status": "info",
            "message": "File creation requires specific path and name",
            "data": None
        }
    
    def _delete_file(self, text: str) -> Dict[str, Any]:
        """Delete a file or folder"""
        return {
            "status": "info",
            "message": "File deletion requires specific path",
            "data": None
        }
    
    def _copy_file(self, text: str) -> Dict[str, Any]:
        """Copy a file or folder"""
        return {
            "status": "info",
            "message": "File copy requires source and destination paths",
            "data": None
        }
    
    def _move_file(self, text: str) -> Dict[str, Any]:
        """Move a file or folder"""
        return {
            "status": "info",
            "message": "File move requires source and destination paths",
            "data": None
        }
