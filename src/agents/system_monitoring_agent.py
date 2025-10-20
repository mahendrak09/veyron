"""
System Monitoring Agent - The Sentinel
Monitors system health and performance
"""

from typing import Dict, Any
from .base_agent import BaseAgent

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False


class SystemMonitoringAgent(BaseAgent):
    """
    Agent responsible for system monitoring
    Responsibilities:
    - Track CPU, RAM, and storage usage
    - Alert on performance issues
    - Proactive performance recommendations
    """
    
    def __init__(self):
        super().__init__(
            name="System Monitoring Sentinel",
            description="Monitors system health and performance"
        )
        
        if not PSUTIL_AVAILABLE:
            print("[SystemMonitoring] psutil not available")
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        intent = task.get("intent", "")
        return intent == "monitoring"
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute system monitoring task"""
        if not PSUTIL_AVAILABLE:
            return {
                "status": "error",
                "message": "System monitoring not available (psutil not installed)",
                "data": None
            }
        
        system_info = self.get_system_status()
        
        # Check for issues
        warnings = []
        if system_info.get("cpu_percent", 0) > 80:
            warnings.append("High CPU usage detected")
        if system_info.get("memory_percent", 0) > 80:
            warnings.append("High memory usage detected")
        if system_info.get("disk_percent", 0) > 90:
            warnings.append("Low disk space")
        
        message = "System is running normally"
        if warnings:
            message = "System warnings: " + ", ".join(warnings)
        
        return {
            "status": "success",
            "message": message,
            "data": system_info
        }
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status"""
        if not PSUTIL_AVAILABLE:
            return {}
        
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            return {
                "cpu_percent": cpu_percent,
                "memory_percent": memory.percent,
                "memory_available_gb": memory.available / (1024**3),
                "disk_percent": disk.percent,
                "disk_free_gb": disk.free / (1024**3)
            }
        except Exception as e:
            print(f"[SystemMonitoring] Error getting system status: {e}")
            return {}
    
    def check_performance_issues(self) -> list:
        """Check for performance issues"""
        issues = []
        status = self.get_system_status()
        
        if status.get("cpu_percent", 0) > 80:
            issues.append({
                "type": "cpu",
                "severity": "high",
                "message": f"CPU usage at {status['cpu_percent']}%"
            })
        
        if status.get("memory_percent", 0) > 80:
            issues.append({
                "type": "memory",
                "severity": "high",
                "message": f"Memory usage at {status['memory_percent']}%"
            })
        
        if status.get("disk_percent", 0) > 90:
            issues.append({
                "type": "disk",
                "severity": "medium",
                "message": f"Disk usage at {status['disk_percent']}%"
            })
        
        return issues
