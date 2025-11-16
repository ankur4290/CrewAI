from crewai import Agent
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from config import OPENAI_API_KEY, CONTENT_THEMES

# Initialize tools
search_tool = SerperDevTool()
scrape_tool = ScrapeWebsiteTool()

content_creator = Agent(
    role='Content Creator',
    goal='Generate engaging social media post ideas and create platform-specific content',
    backstory='You are a creative content strategist with expertise in crafting viral social media posts. You understand what resonates with audiences across different platforms.',
    tools=[search_tool],
    verbose=True,
    allow_delegation=False,
    llm='gpt-4'
)

hashtag_researcher = Agent(
    role='Hashtag Researcher',
    goal='Research and identify trending and relevant hashtags for social media posts',
    backstory='You are a social media analytics expert who specializes in hashtag research and trend analysis. You know which hashtags drive engagement.',
    tools=[search_tool, scrape_tool],
    verbose=True,
    allow_delegation=False,
    llm='gpt-4'
)

scheduler = Agent(
    role='Scheduling Agent',
    goal='Optimize posting times and schedule content across multiple platforms',
    backstory='You are a timing expert who understands audience behavior and optimal posting schedules for maximum engagement.',
    tools=[],
    verbose=True,
    allow_delegation=False,
    llm='gpt-4'
)

analytics_agent = Agent(
    role='Analytics Agent',
    goal='Track engagement metrics and provide performance insights',
    backstory='You are a data analyst specializing in social media metrics. You provide actionable insights to improve content strategy.',
    tools=[scrape_tool],
    verbose=True,
    allow_delegation=False,
    llm='gpt-4'
)
