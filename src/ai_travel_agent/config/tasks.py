from crewai import Task
import yaml
import os

def load_tasks():
    """Load tasks from YAML configuration."""
    config_path = os.path.join(os.path.dirname(__file__), 'tasks.yaml')
    
    with open(config_path, 'r') as file:
        tasks_config = yaml.safe_load(file)
    
    tasks = []
    for task_name, config in tasks_config.items():
        task = Task(
            description=config['description'],
            agent=config['agent'],
            expected_output=config['expected_output']
        )
        tasks.append(task)
    
    return tasks

# Export tasks for use in crew.py
tasks = load_tasks()
