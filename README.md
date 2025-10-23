# CrewAI News Analysis

This project demonstrates the use of CrewAI library to create AI agents that work together to analyze news articles.

## Overview

The script creates two AI agents:
1. **News Reader Agent** - Extracts key points from news articles
2. **Summary Writer Agent** - Creates clear, 3-sentence summaries

## Files

- `news_analysis_crew.py` - Main script with CrewAI implementation
- `run_news_analysis.py` - Simple runner script that installs dependencies
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Quick Start

### Option 1: Using the runner script (Recommended)
```bash
python run_news_analysis.py
```

### Option 2: Manual installation
```bash
# Install dependencies
pip install -r requirements.txt

# Run the analysis
python news_analysis_crew.py
```

## Sample Output

The script processes this sample article:
> "OpenAI released a new version of its AI model, which improves performance and reduces hallucinations. The new model is also more energy efficient, and OpenAI plans to integrate it into its existing products over the coming months."

The agents will:
1. Extract key points from the article
2. Create a clear 3-sentence summary
3. Display the final result

## Requirements

- Python 3.7+
- CrewAI library
- Internet connection (for AI model access)

## Features

- **Sequential Processing**: Agents work in sequence for optimal results
- **Detailed Logging**: Verbose output shows agent thinking process
- **Custom Roles**: Each agent has specific role, goal, and backstory
- **Structured Tasks**: Clear task definitions with expected outputs
