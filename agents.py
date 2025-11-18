import tweepy
import requests
from crewai import Agent
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from config import (
    OPENAI_API_KEY, CONTENT_THEMES,
    TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_TOKEN_SECRET,
    LINKEDIN_ACCESS_TOKEN, LINKEDIN_CLIENT_ID,
    INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_USER_ID,
    logger
)

# Initialize tools
search_tool = SerperDevTool()
scrape_tool = ScrapeWebsiteTool()

# Initialize API clients with error handling
try:
    twitter_client = tweepy.Client(
        consumer_key=TWITTER_API_KEY,
        consumer_secret=TWITTER_API_SECRET,
        access_token=TWITTER_ACCESS_TOKEN,
        access_token_secret=TWITTER_ACCESS_TOKEN_SECRET
    )
    logger.info("Twitter API client initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Twitter client: {e}")
    twitter_client = None

linkedin_headers = {
    'Authorization': f'Bearer {LINKEDIN_ACCESS_TOKEN}',
    'X-Restli-Protocol-Version': '2.0.0'
}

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

# Posting functions with error handling
def post_to_twitter(content):
    """Post content to Twitter/X"""
    if not twitter_client:
        logger.error("Twitter client not initialized")
        return None
    try:
        response = twitter_client.create_tweet(text=content)
        logger.info(f"Posted to Twitter: {response.data['id']}")
        return response.data['id']
    except Exception as e:
        logger.error(f"Failed to post to Twitter: {e}")
        return None

def post_to_linkedin(content):
    """Post content to LinkedIn"""
    try:
        url = "https://api.linkedin.com/v2/ugcPosts"
        payload = {
            "author": f"urn:li:person:{LINKEDIN_CLIENT_ID}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": content
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }
        response = requests.post(url, headers=linkedin_headers, json=payload)
        if response.status_code == 201:
            logger.info("Posted to LinkedIn successfully")
            return response.json()['id']
        else:
            logger.error(f"Failed to post to LinkedIn: {response.text}")
            return None
    except Exception as e:
        logger.error(f"Error posting to LinkedIn: {e}")
        return None

def post_to_instagram(content):
    """Post content to Instagram (text-only for Basic Display API)"""
    try:
        # Instagram Basic Display API doesn't support posting, only reading
        # This is a placeholder - in production, use Instagram Graph API
        logger.warning("Instagram Basic Display API doesn't support posting. Use Graph API for production.")
        return None
    except Exception as e:
        logger.error(f"Error with Instagram: {e}")
        return None
