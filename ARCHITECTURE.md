# VEYRON Architecture Documentation

## Overview

VEYRON is built on a **Multi-Agent Architecture** where specialized AI agents collaborate to provide a comprehensive digital companion experience. This document explains the technical architecture and design decisions.

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      User Interface Layer                    │
│  ┌──────────────────┐           ┌───────────────────┐       │
│  │   CLI Interface  │           │   GUI (PyQt6)     │       │
│  └──────────────────┘           └───────────────────┘       │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      VEYRON Core                             │
│                   (Orchestrator Layer)                       │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     Master Router                            │
│              (Central Nervous System)                        │
│  • Intent Detection                                          │
│  • Agent Selection                                           │
│  • Task Routing                                              │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│   System     │   │  Emotional   │   │  Web Search  │
│   Command    │   │  Companion   │   │    Oracle    │
│   Executor   │   │              │   │              │
└──────────────┘   └──────────────┘   └──────────────┘
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│  Automation  │   │ Notification │   │    Data      │
│  Automator   │   │   Watcher    │   │ Management   │
│              │   │              │   │   Guardian   │
└──────────────┘   └──────────────┘   └──────────────┘
        ▼                   ▼                   ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│   System     │   │    Email     │   │Personalization│
│  Monitoring  │   │  Checking    │   │    Mentor    │
│   Sentinel   │   │  Messenger   │   │              │
└──────────────┘   └──────────────┘   └──────────────┘
        │                   │                   │
        └───────────────────┼───────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      Data Layer                              │
│  • SQLite Database (Encrypted)                               │
│  • User Preferences                                          │
│  • Habits & Patterns                                         │
│  • Scheduled Tasks                                           │
└─────────────────────────────────────────────────────────────┘
```

## Core Components

### 1. User Interface Layer

#### CLI Interface
- Simple command-line interaction
- Text-based input/output
- Ideal for terminal users and automation
- Low resource usage

#### GUI Interface (PyQt6)
- Modern graphical interface
- Chat-style interaction
- Visual feedback
- User-friendly for non-technical users

### 2. VEYRON Core

The orchestrator that:
- Initializes all agents
- Manages agent lifecycle
- Coordinates data flow
- Handles user sessions
- Logs interactions for personalization

### 3. Master Router

The "Central Nervous System" of VEYRON:

**Intent Detection Engine**
- Analyzes user input text
- Identifies action intent
- Maps to appropriate agent

**Supported Intents:**
- `system_command` - System operations
- `file_operation` - File management
- `email` - Email related tasks
- `search` - Information retrieval
- `automation` - Scheduling and automation
- `monitoring` - System health checks
- `emotional` - Emotional support
- `conversation` - General chat

**Routing Logic:**
1. Receive user input
2. Detect intent
3. Find capable agent
4. Execute task
5. Return response

### 4. Specialist Agents

Each agent follows the **BaseAgent** interface:

```python
class BaseAgent(ABC):
    def can_handle(task) -> bool
    def execute(task) -> Dict
    def get_info() -> Dict
```

#### Agent 1: System Command Executor
**Purpose:** System-level operations

**Capabilities:**
- Open/close applications
- System power control (shutdown, restart, sleep)
- File operations (create, delete, copy, move)

**Technologies:**
- `subprocess` - Process management
- `os`, `shutil` - File system operations

#### Agent 2: Emotional Companion (The Empath)
**Purpose:** Emotional intelligence and support

**Capabilities:**
- Emotion detection (6+ emotions)
- Empathetic responses
- Proactive care suggestions
- Time-based wellness reminders

**Emotion Spectrum:**
- Happy, Sad, Frustrated
- Excited, Tired, Stressed
- Neutral

**Features:**
- Context-aware responses
- Break suggestions
- Wellness reminders

#### Agent 3: Web Search Oracle
**Purpose:** AI-powered information retrieval

**Capabilities:**
- Natural language question answering
- Web search
- Information summarization
- Conversational AI

**Technologies:**
- Google Gemini API
- Natural Language Understanding

#### Agent 4: Automation Automator
**Purpose:** Task scheduling and automation

**Capabilities:**
- Schedule future tasks
- Recurring task management
- UI automation (planned)
- Workflow execution

**Technologies:**
- APScheduler - Background task scheduling
- pyautogui - UI automation (planned)

#### Agent 5: Notification Watcher
**Purpose:** Notification management

**Capabilities:**
- Collect notifications
- Filter and prioritize
- Phone integration (via Phone Link)
- Desktop alert monitoring

**Planned Features:**
- Smart notification filtering
- Priority detection
- Auto-responses

#### Agent 6: Data Management Guardian
**Purpose:** Secure data storage

**Capabilities:**
- SQLite database management
- AES-256 encryption
- User preferences storage
- Habit tracking
- Schedule management

**Database Schema:**
- `user_preferences` - Key-value settings
- `user_habits` - Behavior patterns
- `schedules` - Scheduled tasks

**Security:**
- Local-first storage
- AES-256 encryption
- No cloud sync (by design)

#### Agent 7: System Monitoring Sentinel
**Purpose:** System health monitoring

**Capabilities:**
- CPU usage tracking
- RAM monitoring
- Disk space monitoring
- Performance alerts

**Technologies:**
- `psutil` - System metrics

**Alert Thresholds:**
- CPU > 80%: High usage warning
- RAM > 80%: Memory warning
- Disk > 90%: Low space warning

#### Agent 8: Email Checking Messenger
**Purpose:** Email management

**Capabilities:**
- Email access
- New message detection
- Email summarization
- Sender/subject extraction

**Planned Features:**
- Multiple account support
- Smart filtering
- Priority detection

#### Agent 9: Personalization Mentor
**Purpose:** Continuous learning and adaptation

**Capabilities:**
- Learn from interactions
- Store user preferences
- Adapt agent behavior
- Conversation style customization

**Learning Aspects:**
- Common tasks
- Active hours
- Preferred tone
- Conversation patterns

## Data Flow

### Typical Interaction Flow

```
1. User Input
   ↓
2. CLI/GUI → VeyronCore
   ↓
3. VeyronCore → MasterRouter.route_task()
   ↓
4. MasterRouter detects intent
   ↓
5. MasterRouter finds suitable agent
   ↓
6. Agent.execute(task)
   ↓
7. Agent performs action
   ↓
8. Result → MasterRouter
   ↓
9. MasterRouter → VeyronCore
   ↓
10. VeyronCore logs to Personalization
   ↓
11. Response → User
```

### Data Persistence

```
User Interaction
   ↓
PersonalizationAgent.learn_from_interaction()
   ↓
DataManagementAgent.log_habit()
   ↓
SQLite Database (Encrypted)
   ↓
Future Personalization
```

## Design Patterns

### 1. Strategy Pattern
Each agent implements the BaseAgent interface, allowing runtime selection of behavior.

### 2. Router Pattern
Master Router directs requests to appropriate handlers based on intent.

### 3. Observer Pattern
Personalization Agent observes all interactions to learn.

### 4. Singleton Pattern
VeyronCore and MasterRouter are effectively singletons in the application lifecycle.

## Security Architecture

### Privacy-First Design

1. **Local Storage**
   - All data stored locally
   - No cloud synchronization
   - User controls data location

2. **Encryption**
   - AES-256 for sensitive data
   - Encrypted at rest
   - No plaintext storage of private info

3. **Minimal External Communication**
   - Only conversation text to Gemini API
   - No file contents sent externally
   - No screenshots or system info shared

4. **User Consent**
   - Clear permission requests
   - Transparent about data usage
   - Full control over data

### Data Categories

**Never Leaves Local System:**
- File contents
- System information
- Personal schedules
- Email content
- User habits

**Sent to Gemini API:**
- Conversation text only
- User queries
- Command text

## Extensibility

### Adding New Agents

1. Create new agent class:
```python
from src.agents.base_agent import BaseAgent

class MyNewAgent(BaseAgent):
    def __init__(self):
        super().__init__("MyAgent", "Description")
    
    def can_handle(self, task):
        return task.get("intent") == "my_intent"
    
    def execute(self, task):
        # Implementation
        return {"status": "success", "message": "Done"}
```

2. Register in VeyronCore:
```python
new_agent = MyNewAgent()
self.router.register_agent(new_agent)
```

3. Add intent detection in MasterRouter

### Configuration

Environment variables in `.env`:
- `GEMINI_API_KEY` - AI capabilities
- `DATABASE_PATH` - Custom database location
- `LOG_LEVEL` - Logging verbosity

## Performance Considerations

### Resource Usage

**Memory:**
- Base: ~50-100 MB
- With GUI: +50 MB
- Per agent: ~5-10 MB

**CPU:**
- Idle: <1%
- Active processing: 5-15%
- AI queries: Depends on Gemini API

**Disk:**
- Installation: ~100 MB
- Database: <10 MB (grows with usage)
- Logs: Configurable

### Optimization Strategies

1. **Lazy Loading**: Agents initialized only when needed
2. **Caching**: Database queries cached
3. **Async Operations**: Background tasks don't block UI
4. **Resource Monitoring**: Self-monitoring prevents system overload

## Error Handling

### Graceful Degradation

- Missing dependencies: Feature-specific warnings
- API failures: Fallback to local processing
- Database errors: In-memory cache
- Agent failures: Error message to user

### Logging

- INFO: Normal operations
- WARNING: Degraded functionality
- ERROR: Operation failures
- DEBUG: Detailed diagnostics

## Testing Strategy

### Unit Tests
- Individual agent functionality
- Intent detection
- Data operations

### Integration Tests
- Multi-agent coordination
- End-to-end flows
- Database persistence

### Manual Testing
- GUI interaction
- Voice I/O (when implemented)
- Real-world scenarios

## Future Architecture Plans

### V2.1 Enhancements
- Voice I/O integration
- Real-time notifications
- Advanced UI automation

### V2.2 Cross-Platform
- macOS support (PyObjC integration)
- Linux support (D-Bus integration)
- Platform abstraction layer

### V3.0 Advanced Features
- Plugin system for third-party agents
- Distributed agent architecture
- Cloud sync option (opt-in)
- Mobile companion app

## Conclusion

VEYRON's architecture prioritizes:
- **Modularity**: Easy to extend and maintain
- **Privacy**: Local-first, encrypted storage
- **Efficiency**: Minimal resource usage
- **Reliability**: Graceful error handling
- **User Experience**: Simple yet powerful

This foundation supports current features while enabling future growth.
