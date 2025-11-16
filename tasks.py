from crewai import Task
from agents import content_creator, hashtag_researcher, scheduler, analytics_agent
from config import CONTENT_THEMES, PLATFORMS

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

track_engagement_task = Task(
    description="Monitor engagement metrics for posted content and provide performance analysis. Identify top-performing posts and suggest improvements.",
    expected_output="Engagement reports and performance insights.",
    agent=analytics_agent,
    context=[schedule_posts_task]
)
