# CrewAI Travel Agent

This project demonstrates the use of CrewAI library to create AI agents that work together to create personalized travel plans.

## Overview

The script creates two AI agents:
1. **Travel Planner Agent** - Creates detailed itineraries and recommendations
2. **Travel Reporter Agent** - Generates comprehensive travel reports

## Files

- `travel_agent_crew.py` - Main travel agent script with CrewAI implementation
- `run_travel_agent.py` - Simple runner script that installs dependencies
- `news_analysis_crew.py` - Original news analysis script
- `run_news_analysis.py` - News analysis runner script
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Quick Start

### Option 1: Using the runner script (Recommended)
```bash
python3 run_travel_agent.py
```

### Option 2: Manual installation
```bash
# Install dependencies
pip install -r requirements.txt

# Run the travel agent
python3 travel_agent_crew.py
```

## How It Works

The travel agent will interactively ask you for:

1. **📍 Origin** - Where you're traveling from
2. **🎯 Destination** - Where you want to go
3. **📅 Travel Dates** - When you want to travel
4. **⏰ Duration** - How long your trip will be
5. **🎨 Interests** - What you're interested in (culture, adventure, food, etc.)
6. **💰 Budget** - Your budget range
7. **👥 Travelers** - Number of people traveling

## Sample Interaction

```
🌍 Welcome to AI Travel Agent!
==================================================
Please provide the following information for your trip:

📍 Where are you traveling from? (city, country): New York, USA
🎯 Where do you want to go? (city, country): Tokyo, Japan
📅 When do you want to travel? (e.g., Dec 2025, Summer 2026): Spring 2025
⏰ How long is your trip? (e.g., 7 days, 2 weeks): 10 days
🎨 What are your interests? (e.g., culture, adventure, food, relaxation): culture, food, technology
💰 What's your budget range? (e.g., $2000-3000, moderate, luxury): $3000-4000
👥 Number of travelers: 2

✨ Great! Creating your personalized travel plan...
```

## Output

The agents will create:
- **Detailed Itinerary** - Day-by-day plans with specific activities
- **Attraction Recommendations** - Based on your interests
- **Dining Suggestions** - Local restaurants and food experiences
- **Accommodation Options** - Hotels/hostels within your budget
- **Practical Information** - Transportation, costs, timing
- **Cultural Insights** - Local customs and tips
- **Budget Breakdown** - Cost estimates and planning

## Requirements

- Python 3.7+
- CrewAI library
- Internet connection (for AI model access)

## Features

- **Interactive Input**: Prompts for all necessary travel information
- **Sequential Processing**: Agents work in sequence for optimal results
- **Detailed Logging**: Verbose output shows agent thinking process
- **Custom Roles**: Each agent has specific role, goal, and backstory
- **Structured Tasks**: Clear task definitions with expected outputs
- **Personalized Planning**: Tailored recommendations based on your preferences
