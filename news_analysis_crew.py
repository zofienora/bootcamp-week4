#!/usr/bin/env python3
"""
CrewAI News Analysis Script

This script uses CrewAI to create two AI agents:
1. News Reader Agent - extracts key points from news articles
2. Summary Writer Agent - creates clear 3-sentence summaries

The agents work together to process the provided news article.
"""

from crewai import Agent, Task, Crew, Process
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class NewsAnalysisInput(BaseModel):
    """Input schema for news analysis."""
    article_text: str = Field(description="The news article text to analyze")


class NewsAnalysisTool(BaseTool):
    """Custom tool for news analysis."""
    name: str = "news_analysis_tool"
    description: str = "Analyzes news articles and extracts key information"
    args_schema: Type[BaseModel] = NewsAnalysisInput

    def _run(self, article_text: str) -> str:
        """Process the news article and return key points."""
        # This is a simple implementation - in a real scenario, 
        # you might use more sophisticated NLP tools
        return f"Analyzed article: {article_text[:100]}..."


def main():
    """Main function to run the CrewAI news analysis."""
    
    # Sample news article
    sample_article = (
        "OpenAI released a new version of its AI model, which improves performance "
        "and reduces hallucinations. The new model is also more energy efficient, "
        "and OpenAI plans to integrate it into its existing products over the coming months."
    )
    
    print("🚀 Starting CrewAI News Analysis...")
    print(f"📰 Article to analyze: {sample_article}")
    print("-" * 60)
    
    # Create the News Reader Agent
    news_reader = Agent(
        role='News Reader',
        goal='Read and analyze news articles to extract the most important key points and information',
        backstory="""You are an experienced journalist and news analyst with over 10 years 
        of experience in breaking down complex news stories. You have a keen eye for 
        identifying the most crucial information and can quickly distill lengthy articles 
        into their essential components. Your expertise lies in understanding the 
        significance of news events and their potential impact.""",
        verbose=True,
        allow_delegation=False
    )
    
    # Create the Summary Writer Agent
    summary_writer = Agent(
        role='Summary Writer',
        goal='Take key points from news analysis and create clear, concise 3-sentence summaries that anyone can understand',
        backstory="""You are a skilled technical writer and communications specialist 
        with a talent for making complex information accessible to general audiences. 
        You excel at taking detailed analysis and transforming it into clear, 
        engaging summaries that capture the essence of the news while remaining 
        easy to understand. Your summaries are always exactly 3 sentences and 
        maintain perfect clarity.""",
        verbose=True,
        allow_delegation=False
    )
    
    # Create tasks for each agent
    news_analysis_task = Task(
        description=f"""
        Analyze the following news article and extract the key points:
        
        Article: "{sample_article}"
        
        Your task is to:
        1. Read the article carefully
        2. Identify the main subject/topic
        3. Extract key facts and important details
        4. Note any significant implications or impacts
        5. Provide a structured list of key points
        
        Focus on the most important information that would be relevant to readers.
        """,
        agent=news_reader,
        expected_output="A structured list of key points extracted from the news article, including the main topic, key facts, and important details."
    )
    
    summary_task = Task(
        description="""
        Take the key points provided by the News Reader and create a clear, 
        concise 3-sentence summary that captures the essence of the news.
        
        Your summary should:
        1. Be exactly 3 sentences
        2. Be clear and easy to understand
        3. Include the most important information
        4. Be engaging and well-written
        5. Avoid jargon or overly technical language
        
        Make sure the summary flows naturally and tells a complete story.
        """,
        agent=summary_writer,
        expected_output="A clear, concise 3-sentence summary of the news article that is easy to understand and captures the key information."
    )
    
    # Create the crew
    crew = Crew(
        agents=[news_reader, summary_writer],
        tasks=[news_analysis_task, summary_task],
        process=Process.sequential,
        verbose=True
    )
    
    # Run the crew
    print("🤖 Starting crew execution...")
    result = crew.kickoff()
    
    print("\n" + "="*60)
    print("📋 FINAL RESULT:")
    print("="*60)
    print(result)
    print("="*60)
    
    return result


if __name__ == "__main__":
    main()
