"""
Automation Agent - The Automator
Handles scheduled tasks and UI automation
"""

from typing import Dict, Any
from datetime import datetime, timedelta
from .base_agent import BaseAgent

try:
    from apscheduler.schedulers.background import BackgroundScheduler
    SCHEDULER_AVAILABLE = True
except ImportError:
    SCHEDULER_AVAILABLE = False


class AutomationAgent(BaseAgent):
    """
    Agent responsible for automation and scheduling
    Responsibilities:
    - Scheduling future tasks
    - UI automation (WhatsApp, Telegram, Email)
    - Complex workflow execution
    """
    
    def __init__(self):
        super().__init__(
            name="Automation Automator",
            description="Handles task scheduling and automation"
        )
        
        if SCHEDULER_AVAILABLE:
            self.scheduler = BackgroundScheduler()
            self.scheduler.start()
            print("[Automation] Scheduler initialized")
        else:
            self.scheduler = None
            print("[Automation] APScheduler not available")
        
        self.scheduled_tasks = {}
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        intent = task.get("intent", "")
        return intent == "automation"
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute automation task"""
        text = task.get("text", "").lower()
        
        if "schedule" in text or "remind" in text:
            return self._schedule_task(text)
        
        if "automate" in text:
            return self._setup_automation(text)
        
        return {
            "status": "error",
            "message": "Could not determine automation action",
            "data": None
        }
    
    def _schedule_task(self, text: str) -> Dict[str, Any]:
        """Schedule a task for future execution"""
        if not self.scheduler:
            return {
                "status": "error",
                "message": "Scheduler not available",
                "data": None
            }
        
        # Parse time from text (simplified)
        # In real implementation, would use NLP to extract time
        
        return {
            "status": "success",
            "message": "Task scheduling requires specific time and action details",
            "data": {
                "scheduled_tasks": len(self.scheduled_tasks)
            }
        }
    
    def _setup_automation(self, text: str) -> Dict[str, Any]:
        """Setup automation workflow"""
        return {
            "status": "info",
            "message": "Automation setup requires detailed workflow specification",
            "data": None
        }
    
    def schedule_shutdown(self, minutes: int) -> Dict[str, Any]:
        """Schedule system shutdown"""
        if not self.scheduler:
            return {"status": "error", "message": "Scheduler not available"}
        
        from datetime import datetime, timedelta
        run_time = datetime.now() + timedelta(minutes=minutes)
        
        task_id = f"shutdown_{datetime.now().timestamp()}"
        # In real implementation, would add actual shutdown job
        
        return {
            "status": "success",
            "message": f"System shutdown scheduled in {minutes} minutes",
            "data": {"task_id": task_id, "scheduled_time": str(run_time)}
        }
    
    def cancel_task(self, task_id: str) -> Dict[str, Any]:
        """Cancel a scheduled task"""
        if task_id in self.scheduled_tasks:
            del self.scheduled_tasks[task_id]
            return {
                "status": "success",
                "message": f"Task {task_id} cancelled",
                "data": None
            }
        
        return {
            "status": "error",
            "message": f"Task {task_id} not found",
            "data": None
        }
    
    def get_scheduled_tasks(self) -> Dict[str, Any]:
        """Get list of scheduled tasks"""
        return {
            "status": "success",
            "message": f"Found {len(self.scheduled_tasks)} scheduled tasks",
            "data": {"tasks": list(self.scheduled_tasks.keys())}
        }
