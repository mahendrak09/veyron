"""
Web Search and Information Agent - The Oracle
Provides information and answers questions using Gemini API
"""

import os
from typing import Dict, Any
from .base_agent import BaseAgent

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False


class WebSearchAgent(BaseAgent):
    """
    Agent responsible for information retrieval and web search
    Responsibilities:
    - Answering questions
    - Web search
    - Information summarization
    """
    
    def __init__(self, api_key: str = None):
        super().__init__(
            name="Web Search Oracle",
            description="Provides information and answers using AI"
        )
        
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.model = None
        
        if GEMINI_AVAILABLE and self.api_key:
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-pro')
                print("[WebSearch] Gemini API configured successfully")
            except Exception as e:
                print(f"[WebSearch] Failed to configure Gemini: {e}")
        else:
            print("[WebSearch] Gemini API not available or API key not set")
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        intent = task.get("intent", "")
        return intent in ["search", "conversation"]
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute search or information request"""
        text = task.get("text", "")
        
        if not self.model:
            return {
                "status": "error",
                "message": "Gemini API not configured. Please set GEMINI_API_KEY environment variable.",
                "data": None
            }
        
        try:
            # Generate response using Gemini
            response = self.model.generate_content(text)
            
            return {
                "status": "success",
                "message": response.text,
                "data": {
                    "query": text,
                    "source": "gemini"
                }
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to get response: {str(e)}",
                "data": None
            }
    
    def search_web(self, query: str) -> Dict[str, Any]:
        """Search the web for information"""
        # This would integrate with actual web search
        # For now, using Gemini to answer
        return self.execute({"text": query, "intent": "search"})
    
    def summarize(self, text: str) -> Dict[str, Any]:
        """Summarize given text"""
        prompt = f"Please summarize the following text concisely:\n\n{text}"
        return self.execute({"text": prompt, "intent": "search"})
