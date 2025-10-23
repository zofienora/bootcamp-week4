from crewai import Agent
import yaml
import os

def load_agents():
    """Load agents from YAML configuration."""
    config_path = os.path.join(os.path.dirname(__file__), 'agents.yaml')
    
    with open(config_path, 'r') as file:
        agents_config = yaml.safe_load(file)
    
    agents = []
    for agent_name, config in agents_config.items():
        agent = Agent(
            role=config['role'],
            goal=config['goal'],
            backstory=config['backstory'],
            verbose=config.get('verbose', True),
            allow_delegation=config.get('allow_delegation', False)
        )
        agents.append(agent)
    
    return agents

# Export agents for use in crew.py
agents = load_agents()
