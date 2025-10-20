# Contributing to VEYRON

Thank you for your interest in contributing to VEYRON! This document provides guidelines for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Maintain professional communication

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. Create a new issue with:
   - Clear title
   - Steps to reproduce
   - Expected vs actual behavior
   - System information (OS, Python version)
   - Error messages/logs

### Suggesting Features

1. Open an issue with tag `enhancement`
2. Describe the feature clearly
3. Explain the use case
4. Consider implementation complexity

### Contributing Code

#### 1. Setup Development Environment

```bash
# Fork the repository
git clone https://github.com/YOUR_USERNAME/veyron.git
cd veyron

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest black flake8
```

#### 2. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

#### 3. Make Changes

Follow these guidelines:

**Code Style:**
- Follow PEP 8 conventions
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and small

**Example:**
```python
def process_user_input(user_input: str) -> Dict[str, Any]:
    """
    Process user input and return structured data
    
    Args:
        user_input: Raw user input string
        
    Returns:
        Dictionary with processed data
    """
    # Implementation
    pass
```

#### 4. Test Your Changes

```bash
# Run existing tests
python tests/test_basic.py

# Test manually
python main.py --mode cli
```

#### 5. Commit Changes

```bash
# Stage changes
git add .

# Commit with clear message
git commit -m "Add feature: description of your changes"
```

**Commit Message Guidelines:**
- Use present tense ("Add feature" not "Added feature")
- First line: brief summary (50 chars or less)
- Add detailed description if needed
- Reference issues: "Fixes #123"

#### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear title
- Description of changes
- Reference to related issues
- Screenshots (for UI changes)

## Development Guidelines

### Adding a New Agent

1. Create agent file in `src/agents/`
2. Inherit from `BaseAgent`
3. Implement `can_handle()` and `execute()`
4. Register in `VeyronCore._initialize_agents()`
5. Update documentation

**Example:**
```python
# src/agents/my_agent.py
from .base_agent import BaseAgent
from typing import Dict, Any

class MyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="My Agent",
            description="Agent description"
        )
    
    def can_handle(self, task: Dict[str, Any]) -> bool:
        return task.get("intent") == "my_intent"
    
    def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        # Implementation
        return {
            "status": "success",
            "message": "Done!",
            "data": {}
        }
```

### Adding Tests

Create test file in `tests/`:

```python
# tests/test_my_feature.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.agents.my_agent import MyAgent

def test_my_agent():
    agent = MyAgent()
    task = {"intent": "my_intent", "text": "test"}
    
    assert agent.can_handle(task) == True
    result = agent.execute(task)
    assert result["status"] == "success"
    
    print("✓ Test passed")
```

### Code Review Process

1. Maintainer reviews PR
2. Feedback provided if needed
3. Changes requested or approved
4. Merge when approved

## Project Structure

```
veyron/
├── src/
│   ├── agents/          # All specialist agents
│   ├── gui/            # GUI components
│   ├── utils/          # Utility functions
│   └── veyron_core.py  # Main orchestrator
├── tests/              # Test files
├── main.py            # Entry point
├── requirements.txt   # Dependencies
└── docs/              # Documentation
```

## Areas We Need Help

### High Priority
- [ ] Voice I/O implementation (speech recognition & TTS)
- [ ] Advanced email integration
- [ ] UI automation for messaging apps
- [ ] macOS/Linux platform support

### Medium Priority
- [ ] More comprehensive tests
- [ ] Performance optimization
- [ ] Better error handling
- [ ] Documentation improvements

### Nice to Have
- [ ] More agent examples
- [ ] Plugin system
- [ ] Configuration UI
- [ ] Internationalization

## Questions?

- Open an issue with tag `question`
- Check existing documentation
- Review closed issues for similar questions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be:
- Listed in README.md
- Mentioned in release notes
- Credited in commits

Thank you for contributing to VEYRON! 🚀
