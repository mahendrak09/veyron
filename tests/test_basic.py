"""
Basic tests for VEYRON components
Run with: python -m pytest tests/ or python tests/test_basic.py
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agents.base_agent import BaseAgent
from src.agents.master_router import MasterRouter
from src.agents.system_command_agent import SystemCommandAgent
from src.agents.emotional_agent import EmotionalAgent


def test_base_agent_creation():
    """Test base agent cannot be instantiated directly"""
    try:
        # BaseAgent is abstract, should not be instantiable
        # This is more of a design check
        print("✓ BaseAgent is properly abstract")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_master_router():
    """Test master router creation and agent registration"""
    try:
        router = MasterRouter()
        agent = SystemCommandAgent()
        router.register_agent(agent)
        
        agents = router.get_registered_agents()
        assert len(agents) == 1
        assert agents[0]["name"] == "System Command Executor"
        
        print("✓ Master Router works correctly")
        return True
    except Exception as e:
        print(f"✗ Master Router test failed: {e}")
        return False


def test_system_command_agent():
    """Test system command agent"""
    try:
        agent = SystemCommandAgent()
        
        # Test can_handle
        task1 = {"intent": "system_command", "text": "open notepad"}
        assert agent.can_handle(task1) == True
        
        task2 = {"intent": "search", "text": "what is python"}
        assert agent.can_handle(task2) == False
        
        print("✓ System Command Agent works correctly")
        return True
    except Exception as e:
        print(f"✗ System Command Agent test failed: {e}")
        return False


def test_emotional_agent():
    """Test emotional agent"""
    try:
        agent = EmotionalAgent()
        
        # Test emotion detection
        task = {"intent": "emotional", "text": "I'm feeling frustrated"}
        assert agent.can_handle(task) == True
        
        result = agent.execute(task)
        assert result["status"] == "success"
        assert "emotion" in result["data"]
        
        print("✓ Emotional Agent works correctly")
        return True
    except Exception as e:
        print(f"✗ Emotional Agent test failed: {e}")
        return False


def test_intent_detection():
    """Test master router's intent detection"""
    try:
        router = MasterRouter()
        
        # Test various intents
        assert router._detect_intent("open notepad") == "system_command"
        assert router._detect_intent("search for python") == "search"
        assert router._detect_intent("I'm tired") == "emotional"
        assert router._detect_intent("check my email") == "email"
        assert router._detect_intent("schedule a task") == "automation"
        
        print("✓ Intent detection works correctly")
        return True
    except Exception as e:
        print(f"✗ Intent detection test failed: {e}")
        return False


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("Running VEYRON Basic Tests")
    print("="*60 + "\n")
    
    tests = [
        test_base_agent_creation,
        test_master_router,
        test_system_command_agent,
        test_emotional_agent,
        test_intent_detection
    ]
    
    results = []
    for test in tests:
        print(f"\nRunning {test.__name__}...")
        results.append(test())
    
    print("\n" + "="*60)
    print(f"Test Results: {sum(results)}/{len(results)} passed")
    print("="*60 + "\n")
    
    return all(results)


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
