#!/usr/bin/env python3
"""
CrewAI Travel Agent Runner
This script runs the travel agent using the modular structure.
"""

import sys
import os
import subprocess

def install_requirements():
    """Install required packages."""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def run_travel_agent():
    """Run the travel agent using the modular structure."""
    print("🌍 Running AI Travel Agent...")
    try:
        # Add src to Python path
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        
        # Import and run the main function
        from ai_travel_agent.main import run
        result = run()
        return result
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure all dependencies are installed.")
        return False
    except Exception as e:
        print(f"❌ Error running travel agent: {e}")
        return False

if __name__ == "__main__":
    print("🌍 CrewAI Travel Agent (Modular Structure)")
    print("=" * 50)
    
    # Install dependencies
    if not install_requirements():
        sys.exit(1)
    
    # Run the travel agent
    if not run_travel_agent():
        sys.exit(1)
    
    print("\n🎉 Travel planning completed successfully!")
    print("Bon voyage! ✈️")
