"""
VEYRON Usage Examples
Demonstrates how to use VEYRON programmatically
"""

import os
import sys

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.veyron_core import VeyronCore


def example_basic_usage():
    """Basic usage example"""
    print("\n" + "="*60)
    print("Example 1: Basic Usage")
    print("="*60)
    
    # Initialize VEYRON
    veyron = VeyronCore()
    
    # Process various commands
    commands = [
        "how are you",
        "I'm feeling tired",
        "system status",
    ]
    
    for command in commands:
        print(f"\nCommand: {command}")
        result = veyron.process_input(command)
        print(f"Response: {result.get('message', 'No response')}\n")
    
    veyron.shutdown()


def example_with_gemini_api():
    """Example with Gemini API configured"""
    print("\n" + "="*60)
    print("Example 2: With Gemini API")
    print("="*60)
    
    # Get API key from environment
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("Skipping: GEMINI_API_KEY not set")
        return
    
    # Initialize with API key
    veyron = VeyronCore(api_key=api_key)
    
    # Ask AI-powered questions
    questions = [
        "what is artificial intelligence",
        "explain quantum computing briefly",
    ]
    
    for question in questions:
        print(f"\nQuestion: {question}")
        result = veyron.process_input(question)
        print(f"Answer: {result.get('message', 'No answer')}\n")
    
    veyron.shutdown()


def example_emotional_interaction():
    """Example of emotional intelligence"""
    print("\n" + "="*60)
    print("Example 3: Emotional Intelligence")
    print("="*60)
    
    veyron = VeyronCore()
    
    # Various emotional states
    emotions = [
        "I'm so happy today!",
        "I'm feeling frustrated with this bug",
        "I'm tired and need a break",
        "This is exciting!",
    ]
    
    for emotion in emotions:
        print(f"\nUser: {emotion}")
        result = veyron.process_input(emotion)
        print(f"VEYRON: {result.get('message', 'No response')}")
        
        # Check if break suggested
        data = result.get('data', {})
        if data.get('proactive_care'):
            print("  [Proactive care suggestion provided]")
    
    veyron.shutdown()


def example_system_monitoring():
    """Example of system monitoring"""
    print("\n" + "="*60)
    print("Example 4: System Monitoring")
    print("="*60)
    
    veyron = VeyronCore()
    
    # Get system status directly
    monitoring_agent = veyron.agents.get("monitoring")
    if monitoring_agent:
        status = monitoring_agent.get_system_status()
        print("\nSystem Status:")
        print(f"  CPU: {status.get('cpu_percent', 'N/A')}%")
        print(f"  Memory: {status.get('memory_percent', 'N/A')}%")
        print(f"  Disk: {status.get('disk_percent', 'N/A')}%")
        
        # Check for issues
        issues = monitoring_agent.check_performance_issues()
        if issues:
            print("\nPerformance Issues Detected:")
            for issue in issues:
                print(f"  - {issue['message']} [{issue['severity']}]")
        else:
            print("\nNo performance issues detected.")
    
    veyron.shutdown()


def example_data_management():
    """Example of data management"""
    print("\n" + "="*60)
    print("Example 5: Data Management")
    print("="*60)
    
    veyron = VeyronCore()
    
    # Store preferences
    data_agent = veyron.agents.get("data")
    if data_agent:
        print("\nStoring user preferences...")
        data_agent.store_preference("theme", "dark")
        data_agent.store_preference("language", "en")
        data_agent.store_preference("notifications", "enabled")
        
        # Retrieve preferences
        print("\nRetrieving preferences...")
        all_prefs = data_agent.get_all_preferences()
        for key, value in all_prefs.items():
            print(f"  {key}: {value}")
        
        # Log a habit
        print("\nLogging user habit...")
        data_agent.log_habit("command", "system status check")
    
    veyron.shutdown()


def example_direct_agent_access():
    """Example of accessing agents directly"""
    print("\n" + "="*60)
    print("Example 6: Direct Agent Access")
    print("="*60)
    
    veyron = VeyronCore()
    
    # Access emotional agent directly
    emotional_agent = veyron.agents.get("emotional")
    if emotional_agent:
        # Get proactive care message
        message = emotional_agent.get_proactive_care_message()
        print(f"\nProactive care: {message}")
    
    # Access personalization agent
    personalization_agent = veyron.agents.get("personalization")
    if personalization_agent:
        # Get user habits
        habits = personalization_agent.get_user_habits()
        print(f"\nUser habits: {habits}")
    
    veyron.shutdown()


def main():
    """Run all examples"""
    print("\n" + "="*70)
    print("VEYRON - Usage Examples")
    print("="*70)
    
    examples = [
        example_basic_usage,
        example_emotional_interaction,
        example_system_monitoring,
        example_data_management,
        example_direct_agent_access,
        # example_with_gemini_api,  # Uncomment if you have API key set
    ]
    
    for example in examples:
        try:
            example()
        except Exception as e:
            print(f"\nError in {example.__name__}: {e}")
        
        input("\nPress Enter to continue to next example...")
    
    print("\n" + "="*70)
    print("Examples completed!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
