# VEYRON - Your Digital Companion

> *"Your Digital companion, who not only listens to you, but understands and feels with advanced AI."*

## 🌟 Overview

**VEYRON** is a next-generation, hyper-personalized AI ecosystem designed as a multi-agent desktop assistant. Unlike traditional voice assistants that are merely reactive, VEYRON provides a spontaneous, proactive, and deeply personal experience through a team of specialized AI agents working together.

### Key Features

- 🤖 **Multi-Agent Architecture**: 9 specialized AI agents working in harmony
- 💝 **Emotional Intelligence**: Understands and responds to your emotions
- 🔒 **Privacy First**: All data encrypted and stored locally
- 🎯 **Proactive Care**: Reminds you to take breaks, stay hydrated, and maintain wellbeing
- 🔄 **Advanced Automation**: Schedule tasks, automate workflows
- 📊 **System Monitoring**: Tracks CPU, RAM, and disk usage
- 🌐 **AI-Powered Search**: Integrated with Google Gemini API
- 📧 **Email Management**: Check and summarize emails safely
- 📚 **Continuous Learning**: Adapts to your preferences over time

## 🏗️ Architecture

VEYRON uses a **Multi-Agent Architecture** with a Master Router coordinating specialized agents:

```
User Input → Master Router → Specialist Agents → Response
```

### The Agent Team

1. **System Command Executor** - Handles system operations and file management
2. **Emotional Companion (The Empath)** - Provides emotional support
3. **Web Search Oracle** - AI-powered information retrieval
4. **Automation Automator** - Task scheduling and workflow automation
5. **Notification Watcher** - Manages notifications
6. **Data Management Guardian** - Secure data storage with encryption
7. **System Monitoring Sentinel** - Monitors system health
8. **Email Checking Messenger** - Email management
9. **Personalization Mentor** - Learns and adapts to your behavior

## 📋 Requirements

### System Requirements

- **Operating System**: Windows 10/11 (Linux/macOS support planned)
- **RAM**: Minimum 8GB
- **Processor**: Intel i3 / AMD Ryzen 3 or better
- **Storage**: 500 MB free space
- **Internet**: Required for AI features
- **Microphone**: Good quality (for voice features)

### Software Requirements

- Python 3.8 or higher
- Google Gemini API key (for AI features)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mahendrak09/veyron.git
cd veyron
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Or set it as an environment variable:

```bash
export GEMINI_API_KEY="your_api_key_here"  # Linux/macOS
set GEMINI_API_KEY=your_api_key_here       # Windows
```

### 4. Run VEYRON

**CLI Mode** (recommended for first-time setup):

```bash
python main.py --mode cli
```

**GUI Mode**:

```bash
python main.py --mode gui
```

## 💻 Usage Examples

### Basic Commands

```
You: Open notepad
VEYRON: Opened notepad

You: What's the weather like today?
VEYRON: [AI-powered response using Gemini]

You: I'm feeling frustrated with this bug
VEYRON: It seems you're stuck on something. Would a short break help?

You: Check system status
VEYRON: System is running normally. CPU: 45%, RAM: 62%, Disk: 48%

You: Schedule shutdown in 30 minutes
VEYRON: System shutdown scheduled in 30 minutes
```

### A Day with VEYRON

**8:00 AM** - VEYRON greets you
```
VEYRON: Good Morning! Did you sleep well? You have 3 meetings scheduled today.
```

**11:00 AM** - Email checking
```
You: Any new email from my boss?
VEYRON: Yes, one email with subject 'Project Update'. They say the report is needed by 5 PM today.
```

**2:30 PM** - System monitoring
```
VEYRON: Your system is running slow. Shall I close some non-essential apps?
```

**4:00 PM** - Emotional support
```
You: Ufff, this doesn't work!
VEYRON: It seems you're stuck. How about a 5-minute break?
```

**11:00 PM** - Bedtime reminder
```
You: Schedule computer shutdown in 30 minutes
VEYRON: OK sir. Good Night!
```

## 🛡️ Privacy & Security

VEYRON takes your privacy seriously:

- ✅ **Local-First Storage**: All personal data stored locally in encrypted SQLite database
- ✅ **AES-256 Encryption**: Industry-standard encryption for sensitive data
- ✅ **Minimal Data Sharing**: Only conversation text sent to Gemini API
- ✅ **Transparent Consent**: Clear communication about permissions
- ✅ **User Control**: Full control over your data, can delete anytime
- ✅ **No Data Sales**: Your data is never sold or shared with third parties

## 🗺️ Roadmap

### Current Version: V2.0 (Foundation)

- [x] Multi-agent architecture
- [x] Basic agent implementations
- [x] CLI interface
- [x] GUI interface (PyQt6)
- [x] Gemini API integration
- [x] Database with encryption
- [x] System monitoring
- [x] Emotional intelligence

### Future Versions

**V2.1 - Enhanced Features**
- [ ] Voice I/O (Speech recognition & TTS)
- [ ] Advanced email integration
- [ ] UI automation (WhatsApp, Telegram)
- [ ] Enhanced personalization

**V2.2 - Cross-Platform**
- [ ] macOS support
- [ ] Linux support
- [ ] Mobile companion app

**V3.0 - Advanced AI**
- [ ] Agent marketplace (third-party agents)
- [ ] Advanced learning capabilities
- [ ] Multi-language support
- [ ] Custom agent creation tools

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- PyQt6 for GUI framework
- All open-source libraries used in this project

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact: [Your contact information]

## ⚠️ Disclaimer

VEYRON is an AI assistant tool. While it provides emotional support and companionship, it is not a replacement for human interaction or professional mental health services.

---

**Made with ❤️ by the VEYRON Team**

*Version 2.0.0 - August 2025*