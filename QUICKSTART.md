# VEYRON Quick Start Guide

Get up and running with VEYRON in 5 minutes!

## Prerequisites

- Python 3.8+ installed
- 5 minutes of your time

## Quick Installation

### 1. Get the Code

```bash
git clone https://github.com/mahendrak09/veyron.git
cd veyron
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run VEYRON

```bash
python main.py --mode cli
```

That's it! VEYRON is now running.

## First Commands to Try

Once VEYRON starts, try these commands:

### 1. Emotional Interaction
```
You: how are you
VEYRON: I'm here to help. What can I do for you?

You: I'm feeling tired
VEYRON: You sound tired. Have you taken a break recently?
```

### 2. System Monitoring
```
You: system status
VEYRON: System is running normally. CPU: 45%, RAM: 62%, Disk: 48%
```

### 3. System Commands
```
You: open notepad
VEYRON: Opened notepad
```

### 4. Exit
```
You: exit
VEYRON: Goodbye! Take care!
```

## Enable AI Features (Optional)

To enable AI-powered conversation and web search:

### 1. Get Gemini API Key
- Visit: https://makersuite.google.com/app/apikey
- Sign in with Google account
- Create API key (it's free!)

### 2. Configure VEYRON
```bash
# Create .env file
cp .env.example .env

# Edit .env and add your key
# On Windows: notepad .env
# On Linux/macOS: nano .env
```

Add this line to `.env`:
```
GEMINI_API_KEY=your_api_key_here
```

### 3. Restart VEYRON
```bash
python main.py --mode cli
```

Now try AI features:
```
You: what is artificial intelligence
VEYRON: [AI-powered detailed answer]

You: tell me a joke
VEYRON: [AI-generated joke]
```

## Try GUI Mode

For a graphical interface:

```bash
python main.py --mode gui
```

A window will open with a chat interface.

## What's Next?

- Read [README.md](README.md) for full documentation
- Explore [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system
- Check [INSTALL.md](INSTALL.md) for detailed setup options
- Try different commands and agents

## Common Issues

**"Module not found" error**
```bash
pip install -r requirements.txt
```

**GUI won't start**
```bash
# Use CLI mode instead
python main.py --mode cli
```

**Need help?**
- Check README.md
- Open an issue on GitHub

## Tips

- Start with CLI mode to learn commands
- Use emotional language - VEYRON understands feelings
- Try "system status" to check your computer health
- Ask VEYRON questions - it has AI capabilities
- Type "exit" to quit gracefully

Enjoy your new digital companion! 🚀
