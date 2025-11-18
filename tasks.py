import schedule
import time
from datetime import datetime
from crewai import Task
from agents import content_creator, hashtag_researcher, scheduler, analytics_agent, post_to_twitter, post_to_linkedin, post_to_instagram
from platforms import get_platform_formatter
from config import CONTENT_THEMES, PLATFORMS, POSTING_SCHEDULE, logger

generate_ideas_task = Task(
    description=f"Generate 5 creative post ideas for each theme: {', '.join(CONTENT_THEMES)}. Each idea should be engaging and suitable for social media.",
    expected_output="A list of post ideas categorized by theme.",
    agent=content_creator
)

create_content_task = Task(
    description=f"Create platform-specific content for each post idea. Format appropriately for: {', '.join(PLATFORMS)}. Include captions, text, and any platform-specific elements.",
    expected_output="Platform-formatted content for each post idea.",
    agent=content_creator,
    context=[generate_ideas_task]
)

research_hashtags_task = Task(
    description="Research trending and relevant hashtags for each post idea. Provide 5-10 hashtags per post that are likely to increase engagement.",
    expected_output="Hashtag suggestions for each post idea.",
    agent=hashtag_researcher,
    context=[create_content_task]
)

schedule_posts_task = Task(
    description="Optimize posting times and create a schedule for all content across platforms. Consider audience behavior and platform algorithms.",
    expected_output="A posting schedule with optimal times for each platform and post.",
    agent=scheduler,
    context=[create_content_task, research_hashtags_task]
)

# New task for actual posting
def post_content_task_func():
    """Execute actual posting to social media platforms"""
    try:
        # This would be called by the scheduler
        # Get content from previous tasks (in real implementation, parse from context)
        content = "Sample content from CrewAI pipeline"  # Placeholder
        hashtags = ["#AI", "#Tech", "#SocialMedia"]

        # Post to each platform
        for platform in PLATFORMS:
            formatter = get_platform_formatter(platform)
            formatted_content = formatter(content, hashtags)

            if platform == 'twitter':
                post_id = post_to_twitter(formatted_content)
            elif platform == 'linkedin':
                post_id = post_to_linkedin(formatted_content)
            elif platform == 'instagram':
                post_id = post_to_instagram(formatted_content)

            if post_id:
                logger.info(f"Successfully posted to {platform}: {post_id}")
            else:
                logger.error(f"Failed to post to {platform}")

    except Exception as e:
        logger.error(f"Error in posting task: {e}")

post_content_task = Task(
    description="Execute actual posting of scheduled content to social media platforms using APIs.",
    expected_output="Confirmation of successful posts to each platform.",
    agent=scheduler,  # Using scheduler agent for execution
    context=[schedule_posts_task]
)

track_engagement_task = Task(
    description="Monitor engagement metrics for posted content and provide performance analysis. Identify top-performing posts and suggest improvements.",
    expected_output="Engagement reports and performance insights.",
    agent=analytics_agent,
    context=[post_content_task]
)

# Scheduling functions
def schedule_posts(post_schedule):
    """Schedule posts using the schedule library"""
    try:
        # Parse the schedule from agent output and set up timed jobs
        for platform, times in POSTING_SCHEDULE.items():
            for post_time in times:
                schedule.every().day.at(post_time).do(post_content_task_func).tag(platform)
                logger.info(f"Scheduled {platform} post at {post_time}")

        logger.info("All posts scheduled successfully")
        return True
    except Exception as e:
        logger.error(f"Error scheduling posts: {e}")
        return False

def run_scheduler():
    """Run the scheduler continuously"""
    logger.info("Starting scheduler...")
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute
