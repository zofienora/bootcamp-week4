#!/usr/bin/env python3
"""
CrewAI Travel Agent Script

This script uses CrewAI to create two AI agents for travel planning:
1. Travel Planner Agent - creates detailed itineraries and recommendations
2. Travel Reporter Agent - generates comprehensive travel reports

The agents work together to create personalized travel plans based on user input.
"""

from crewai import Agent, Task, Crew, Process
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class TravelPlanningInput(BaseModel):
    """Input schema for travel planning."""
    origin: str = Field(description="Travel origin location")
    destination: str = Field(description="Travel destination")
    date_range: str = Field(description="Travel dates")
    duration: str = Field(description="Trip duration")
    interests: str = Field(description="Travel interests and preferences")
    budget: str = Field(description="Budget range")
    travelers: str = Field(description="Number of travelers")


class TravelPlanningTool(BaseTool):
    """Custom tool for travel planning."""
    name: str = "travel_planning_tool"
    description: str = "Creates personalized travel itineraries and recommendations"
    args_schema: Type[BaseModel] = TravelPlanningInput

    def _run(self, origin: str, destination: str, date_range: str, duration: str, 
             interests: str, budget: str, travelers: str) -> str:
        """Process travel information and return planning data."""
        return f"Planning trip from {origin} to {destination} for {travelers} travelers, {duration} trip, budget: {budget}"


def collect_travel_information():
    """Collect travel information from user interactively."""
    print("🌍 Welcome to AI Travel Agent!")
    print("=" * 50)
    print("Please provide the following information for your trip:")
    print()
    
    # Collect travel information from user
    origin = input("📍 Where are you traveling from? (city, country): ").strip()
    destination = input("🎯 Where do you want to go? (city, country): ").strip()
    date_range = input("📅 When do you want to travel? (e.g., Dec 2025, Summer 2026): ").strip()
    duration = input("⏰ How long is your trip? (e.g., 7 days, 2 weeks): ").strip()
    interests = input("🎨 What are your interests? (e.g., culture, adventure, food, relaxation): ").strip()
    budget = input("💰 What's your budget range? (e.g., $2000-3000, moderate, luxury): ").strip()
    travelers = input("👥 Number of travelers: ").strip()
    
    print()
    print("✨ Great! Creating your personalized travel plan...")
    print("=" * 50)
    
    return {
        'origin': origin,
        'destination': destination,
        'date_range': date_range,
        'duration': duration,
        'interests': interests,
        'budget': budget,
        'travelers': travelers
    }


def main():
    """Main function to run the CrewAI travel agent."""
    
    # Collect travel information
    travel_info = collect_travel_information()
    
    # Create the Travel Planner Agent
    travel_planner = Agent(
        role='Travel Planner',
        goal='Create detailed, personalized travel itineraries and recommendations based on user preferences, budget, and interests',
        backstory="""You are an expert travel consultant with over 15 years of experience 
        in creating unforgettable travel experiences. You have traveled to over 80 countries 
        and have deep knowledge of local cultures, hidden gems, and practical travel logistics. 
        Your expertise includes finding the best accommodations, restaurants, attractions, 
        and activities that match each traveler's unique interests and budget. You excel at 
        creating balanced itineraries that combine must-see attractions with authentic local 
        experiences.""",
        verbose=True,
        allow_delegation=False
    )
    
    # Create the Travel Reporter Agent
    travel_reporter = Agent(
        role='Travel Reporter',
        goal='Generate comprehensive, well-structured travel reports that summarize the complete travel plan in an engaging and informative format',
        backstory="""You are a professional travel writer and content creator with extensive 
        experience in crafting compelling travel narratives. You have written for major travel 
        publications and understand how to present travel information in an engaging, 
        easy-to-follow format. Your reports are known for being comprehensive yet accessible, 
        combining practical information with inspiring descriptions that help travelers 
        visualize their upcoming adventure.""",
        verbose=True,
        allow_delegation=False
    )
    
    # Create tasks for each agent
    travel_planning_task = Task(
        description=f"""
        Create a comprehensive travel plan for the following trip:
        
        🗺️ TRIP DETAILS:
        - Origin: {travel_info['origin']}
        - Destination: {travel_info['destination']}
        - Travel Dates: {travel_info['date_range']}
        - Duration: {travel_info['duration']}
        - Travelers: {travel_info['travelers']}
        - Budget: {travel_info['budget']}
        - Interests: {travel_info['interests']}
        
        Your task is to:
        1. Research the destination and create a detailed day-by-day itinerary
        2. Recommend specific attractions, restaurants, and activities based on interests
        3. Suggest accommodations that fit the budget and preferences
        4. Include practical information (transportation, timing, costs)
        5. Consider local customs, weather, and seasonal factors
        6. Provide alternative options and backup plans
        
        Focus on creating a realistic, enjoyable, and memorable travel experience.
        """,
        agent=travel_planner,
        expected_output="A detailed travel itinerary with day-by-day plans, specific recommendations for attractions, restaurants, accommodations, and practical travel information."
    )
    
    travel_reporting_task = Task(
        description=f"""
        Create a comprehensive travel report based on the travel plan provided by the Travel Planner.
        
        The report should include:
        1. Executive summary of the trip
        2. Detailed itinerary with daily plans
        3. Key attractions and activities
        4. Dining recommendations
        5. Accommodation suggestions
        6. Practical travel tips and logistics
        7. Budget breakdown and cost estimates
        8. Cultural insights and local customs
        9. Weather and packing recommendations
        10. Emergency contacts and safety information
        
        Format the report in a clear, engaging, and professional manner that the travelers 
        can easily follow and reference during their trip.
        """,
        agent=travel_reporter,
        expected_output="A comprehensive, well-structured travel report that summarizes the complete travel plan in an engaging and informative format."
    )
    
    # Create the crew
    crew = Crew(
        agents=[travel_planner, travel_reporter],
        tasks=[travel_planning_task, travel_reporting_task],
        process=Process.sequential,
        verbose=True
    )
    
    # Run the crew
    print("🤖 Starting AI Travel Agent crew...")
    result = crew.kickoff()
    
    print("\n" + "="*80)
    print("📋 YOUR PERSONALIZED TRAVEL REPORT")
    print("="*80)
    print(result)
    print("="*80)
    
    return result


if __name__ == "__main__":
    main()
