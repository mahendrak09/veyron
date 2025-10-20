# VEYRON Installation Guide

## Prerequisites

Before installing VEYRON, ensure you have:

1. **Python 3.8 or higher**
   - Download from: https://www.python.org/downloads/
   - Make sure to check "Add Python to PATH" during installation

2. **Git** (optional, for cloning)
   - Download from: https://git-scm.com/downloads

3. **Gemini API Key**
   - Get your free API key from: https://makersuite.google.com/app/apikey
   - You'll need a Google account

## Step-by-Step Installation

### Method 1: Using Git (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/mahendrak09/veyron.git
   cd veyron
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On Linux/macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env and add your Gemini API key
   # On Windows, use: notepad .env
   # On Linux/macOS, use: nano .env
   ```

5. **Run VEYRON**
   ```bash
   # CLI mode (recommended for first run)
   python main.py --mode cli

   # GUI mode
   python main.py --mode gui
   ```

### Method 2: Manual Download

1. **Download the repository**
   - Go to: https://github.com/mahendrak09/veyron
   - Click "Code" → "Download ZIP"
   - Extract the ZIP file

2. **Follow steps 2-5 from Method 1**

## Troubleshooting

### Issue: "Module not found" errors

**Solution**: Make sure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "Gemini API not configured"

**Solution**: 
1. Check that your `.env` file exists in the project root
2. Ensure `GEMINI_API_KEY` is set correctly
3. Try running with the API key as an argument:
   ```bash
   python main.py --api-key YOUR_API_KEY_HERE
   ```

### Issue: GUI won't start

**Solution**: PyQt6 may need additional system libraries:
- **Windows**: Usually works out of the box
- **Linux**: Install Qt dependencies:
  ```bash
  sudo apt-get install python3-pyqt6
  ```
- **macOS**: Install via Homebrew:
  ```bash
  brew install pyqt6
  ```

If GUI still doesn't work, use CLI mode instead:
```bash
python main.py --mode cli
```

### Issue: Permission errors on Windows

**Solution**: Run as administrator or check antivirus settings

### Issue: Database errors

**Solution**: Delete the database file and restart:
```bash
rm src/data/veyron.db  # Linux/macOS
del src\data\veyron.db  # Windows
```

## Verifying Installation

Run the test suite to verify everything is working:

```bash
python tests/test_basic.py
```

You should see:
```
Test Results: 5/5 passed
```

## First Run

When you run VEYRON for the first time:

1. **CLI Mode**:
   ```bash
   python main.py --mode cli
   ```
   
   You'll see the VEYRON banner and a prompt:
   ```
   You: 
   ```
   
   Try these commands:
   - `hello` - Get a greeting
   - `how are you` - Emotional interaction
   - `what is Python` - AI-powered search (requires API key)
   - `open notepad` - System command
   - `system status` - Check system health
   - `exit` - Quit VEYRON

2. **GUI Mode**:
   ```bash
   python main.py --mode gui
   ```
   
   A window will open with a chat interface. Type your messages in the input box.

## Updating VEYRON

To get the latest version:

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Uninstallation

1. **Deactivate virtual environment** (if using one):
   ```bash
   deactivate
   ```

2. **Delete the project folder**:
   ```bash
   # On Windows
   rmdir /s veyron

   # On Linux/macOS
   rm -rf veyron
   ```

## Getting Help

If you encounter issues:

1. Check the [Troubleshooting](#troubleshooting) section above
2. Review the [README.md](README.md) for usage information
3. Open an issue on GitHub: https://github.com/mahendrak09/veyron/issues

## Next Steps

After installation, check out:
- [README.md](README.md) - Full documentation
- [Usage Examples](#usage-examples) in README
- Try different agents and commands
- Configure personalization settings

Enjoy using VEYRON! 🚀
