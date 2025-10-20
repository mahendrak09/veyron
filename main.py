"""
VEYRON - Main Entry Point
A Next-Generation Hyper-Personalized AI Ecosystem
"""

import os
import sys
import argparse
from dotenv import load_dotenv

# Add src directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.veyron_core import VeyronCore


def print_banner():
    """Print VEYRON banner"""
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║                          VEYRON                                ║
║        Your Digital Companion - Multi-Agent AI Ecosystem       ║
║                                                                ║
║  "Your Digital companion, who not only listens to you,        ║
║   but understands and feels with advanced AI."                ║
╚═══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def run_cli_mode(veyron: VeyronCore):
    """Run VEYRON in CLI mode"""
    print("\n[CLI Mode] Type your commands or 'exit' to quit.\n")
    
    try:
        while True:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("\n[VEYRON] Goodbye! Take care!")
                break
            
            # Process input
            result = veyron.process_input(user_input)
            
            # Display response
            if result.get("status") == "success":
                print(f"VEYRON: {result.get('message', 'Done!')}\n")
            elif result.get("status") == "error":
                print(f"VEYRON [Error]: {result.get('message', 'Something went wrong')}\n")
            else:
                print(f"VEYRON: {result.get('message', 'Processing...')}\n")
                
    except KeyboardInterrupt:
        print("\n\n[VEYRON] Interrupted. Shutting down...")
    except Exception as e:
        print(f"\n[Error] {e}")
    finally:
        veyron.shutdown()


def run_gui_mode(veyron: VeyronCore):
    """Run VEYRON in GUI mode"""
    try:
        from src.gui.veyron_gui import create_gui
        
        print("\n[GUI Mode] Starting graphical interface...")
        app = create_gui(veyron)
        
        if app:
            sys.exit(app.exec())
        else:
            print("[Error] Could not start GUI. Falling back to CLI mode.")
            run_cli_mode(veyron)
    except ImportError as e:
        print(f"[Error] GUI dependencies not available: {e}")
        print("[Info] Falling back to CLI mode.")
        run_cli_mode(veyron)


def main():
    """Main entry point"""
    # Load environment variables
    load_dotenv()
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="VEYRON - Your Digital Companion"
    )
    parser.add_argument(
        "--mode",
        choices=["cli", "gui"],
        default="cli",
        help="Run mode: CLI or GUI (default: cli)"
    )
    parser.add_argument(
        "--api-key",
        help="Gemini API key (or set GEMINI_API_KEY environment variable)"
    )
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    # Get API key
    api_key = args.api_key or os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("\n[Warning] Gemini API key not provided.")
        print("[Info] Set GEMINI_API_KEY environment variable or use --api-key argument")
        print("[Info] Some features (web search, AI conversation) will be limited.\n")
    
    # Initialize VEYRON
    veyron = VeyronCore(api_key=api_key)
    
    # Run in appropriate mode
    if args.mode == "gui":
        run_gui_mode(veyron)
    else:
        run_cli_mode(veyron)


if __name__ == "__main__":
    main()
