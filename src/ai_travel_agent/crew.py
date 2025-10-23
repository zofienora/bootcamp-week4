from crewai import Crew, Process
from .config.agents import agents
from .config.tasks import tasks

def create_crew():
    """Create and return the travel agent crew."""
    return Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )
