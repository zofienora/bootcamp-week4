#!/usr/bin/env python3
"""
Simple runner script for the CrewAI news analysis.
This script installs dependencies and runs the news analysis.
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

def run_news_analysis():
    """Run the news analysis script."""
    print("🚀 Running news analysis...")
    try:
        # Import and run the main function
        from news_analysis_crew import main
        main()
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure all dependencies are installed.")
        return False
    except Exception as e:
        print(f"❌ Error running analysis: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("🎯 CrewAI News Analysis Runner")
    print("=" * 40)
    
    # Install dependencies
    if not install_requirements():
        sys.exit(1)
    
    # Run the analysis
    if not run_news_analysis():
        sys.exit(1)
    
    print("\n🎉 News analysis completed successfully!")
