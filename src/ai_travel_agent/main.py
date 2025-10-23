def run():
    """Main function to run the travel agent."""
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
    
    # Create inputs dictionary for the crew
    inputs = {
        'origin': origin,
        'destination': destination,
        'date_range': date_range,
        'duration': duration,
        'interests': interests,
        'budget': budget,
        'travelers': travelers
    }
    
    # Import and create crew
    from .crew import create_crew
    crew = create_crew()
    
    # Run the crew with inputs
    result = crew.kickoff(inputs=inputs)
    
    print("\n" + "="*80)
    print("📋 YOUR PERSONALIZED TRAVEL REPORT")
    print("="*80)
    print(result)
    print("="*80)
    
    return result

def train():
    """Training function with default travel inputs."""
    print("🏋️ Training AI Travel Agent...")
    
    # Default training inputs (New York to Paris trip)
    inputs = {
        'origin': 'New York, USA',
        'destination': 'Paris, France',
        'date_range': 'Spring 2025',
        'duration': '7 days',
        'interests': 'culture, food, art, history',
        'budget': '$3000-4000',
        'travelers': '2'
    }
    
    from .crew import create_crew
    crew = create_crew()
    result = crew.kickoff(inputs=inputs)
    
    print("✅ Training completed!")
    return result

def test():
    """Test function with default travel inputs."""
    print("🧪 Testing AI Travel Agent...")
    
    # Default test inputs (New York to Paris trip)
    inputs = {
        'origin': 'New York, USA',
        'destination': 'Paris, France',
        'date_range': 'Spring 2025',
        'duration': '7 days',
        'interests': 'culture, food, art, history',
        'budget': '$3000-4000',
        'travelers': '2'
    }
    
    from .crew import create_crew
    crew = create_crew()
    result = crew.kickoff(inputs=inputs)
    
    print("✅ Testing completed!")
    return result
