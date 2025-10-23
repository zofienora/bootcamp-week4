#!/usr/bin/env python3
"""
Simple runner script for the CrewAI Travel Agent.
This script installs dependencies and runs the travel agent.
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages."""
    print("📦 Installing CrewAI dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def run_travel_agent():
    """Run the travel agent script."""
    print("🚀 Running AI Travel Agent...")
    try:
        # Import and run the main function
        from travel_agent_crew import main
        main()
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure all dependencies are installed.")
        return False
    except Exception as e:
        print(f"❌ Error running travel agent: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("🌍 CrewAI Travel Agent Runner")
    print("=" * 40)
    
    # Install dependencies
    if not install_requirements():
        sys.exit(1)
    
    # Run the travel agent
    if not run_travel_agent():
        sys.exit(1)
    
    print("\n🎉 Travel planning completed successfully!")
    print("Bon voyage! ✈️")
