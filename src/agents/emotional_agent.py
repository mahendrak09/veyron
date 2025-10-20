"""
Emotional Companion Agent - The Empath
Provides emotional support and proactive care
"""

import random
from typing import Dict, Any
from datetime import datetime
from .base_agent import BaseAgent


class EmotionalAgent(BaseAgent):
    """
    Agent responsible for emotional intelligence and companionship
    Responsibilities:
    - Emotion detection (happiness, sadness, frustration, excitement)
    - Empathetic conversation
    - Proactive care (reminders for breaks, water, rest)
    """
    
    def __init__(self):
        super().__init__(
            name="Emotional Companion",
            description="Provides emotional support and proactive care"
        )
        self.emotion_keywords = {
            "happy": ["happy", "great", "wonderful", "amazing", "fantastic", "excellent"],
            "sad": ["sad", "unhappy", "down", "depressed", "upset"],
            "frustrated": ["frustrated", "annoyed", "stuck", "difficult", "ufff", "argh"],
            "excited": ["excited", "thrilled", "can't wait", "looking forward"],
            "tired": ["tired", "exhausted", "sleepy", "worn out", "fatigue"],
            "stressed": ["stressed", "overwhelmed", "pressure", "anxious", "worried"]
        }
        
    def can_handle(self, task: Dict[str, Any]) -> bool:
        """Check if this agent can handle the task"""
        intent = task.get("intent", "")
        text = task.get("text", "").lower()
        
        # Check if it's emotional intent or contains emotional keywords
        if intent == "emotional":
            return True
        
        # Check for emotional keywords
        for emotion, keywords in self.emotion_keywords.items():
            if any(keyword in text for keyword in keywords):
                return True
        
        return False
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute emotional support task"""
        text = task.get("text", "").lower()
        emotion = self._detect_emotion(text)
        
        response = self._generate_empathetic_response(emotion, text)
        
        return {
            "status": "success",
            "message": response,
            "data": {
                "emotion": emotion,
                "proactive_care": self._should_suggest_break(text, emotion)
            }
        }
    
    def _detect_emotion(self, text: str) -> str:
        """Detect emotion from text"""
        for emotion, keywords in self.emotion_keywords.items():
            if any(keyword in text for keyword in keywords):
                return emotion
        return "neutral"
    
    def _generate_empathetic_response(self, emotion: str, text: str) -> str:
        """Generate empathetic response based on detected emotion"""
        responses = {
            "happy": [
                "That's wonderful to hear! I'm glad you're feeling good!",
                "Great! Your positive energy is contagious!",
                "Fantastic! Keep up the good mood!"
            ],
            "sad": [
                "I'm here for you. Is there anything I can help with?",
                "I understand. Sometimes things can be tough. Would you like to talk about it?",
                "It's okay to feel this way. Remember, this too shall pass."
            ],
            "frustrated": [
                "It seems you're stuck on something. Would a short break help?",
                "I can sense your frustration. Let's take a step back and approach this differently.",
                "Taking a 5-minute break might give you a fresh perspective."
            ],
            "excited": [
                "Your enthusiasm is amazing! Tell me more!",
                "That's exciting! I'm happy for you!",
                "Great energy! Let's make the most of it!"
            ],
            "tired": [
                "You sound tired. Have you taken a break recently?",
                "Rest is important. How about a short break?",
                "Your wellbeing matters. Consider taking some time to rest."
            ],
            "stressed": [
                "Take a deep breath. Let's tackle this one step at a time.",
                "Stress is normal, but don't let it overwhelm you. Can I help organize your tasks?",
                "Remember to take care of yourself. Would a break help?"
            ],
            "neutral": [
                "I'm here to help. What can I do for you?",
                "How can I assist you today?",
                "I'm listening. What's on your mind?"
            ]
        }
        
        emotion_responses = responses.get(emotion, responses["neutral"])
        return random.choice(emotion_responses)
    
    def _should_suggest_break(self, text: str, emotion: str) -> bool:
        """Determine if a break should be suggested"""
        # Suggest break for frustrated, tired, or stressed emotions
        return emotion in ["frustrated", "tired", "stressed"]
    
    def get_proactive_care_message(self) -> str:
        """Generate proactive care message"""
        hour = datetime.now().hour
        
        if 9 <= hour < 12:
            return "Remember to stay hydrated! Have you had water recently?"
        elif 12 <= hour < 14:
            return "It's lunch time! Don't forget to eat."
        elif 14 <= hour < 16:
            return "How about a quick stretch? You've been working for a while."
        elif 16 <= hour < 18:
            return "Take a short break. Your eyes need rest from the screen."
        elif 20 <= hour < 23:
            return "It's getting late. Consider wrapping up for the day."
        else:
            return "Remember to take care of yourself!"
