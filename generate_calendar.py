import pandas as pd
from datetime import datetime, timedelta
from config import CONTENT_THEMES, PLATFORMS, POSTING_SCHEDULE, logger
from platforms import get_platform_formatter

def generate_content_calendar(crew_output=None):
    """Generate a month's worth of content calendar using CrewAI output or fallback to sample data"""
    try:
        start_date = datetime.now()
        end_date = start_date + timedelta(days=30)

        calendar_data = []
        post_id = 1

        # Try to parse content from CrewAI output, fallback to sample if not available
        if crew_output:
            # Parse the crew output to extract content ideas, themes, and hashtags
            # This is a simplified parsing - in production, you'd have more robust parsing
            content_ideas = _parse_crew_content(crew_output)
        else:
            content_ideas = _generate_sample_content()

        current_date = start_date
        while current_date <= end_date:
            for theme in CONTENT_THEMES:
                for platform in PLATFORMS:
                    # Get content for this theme from parsed ideas
                    theme_content = content_ideas.get(theme, [])
                    if not theme_content:
                        # Fallback content
                        content = f"Exciting {theme} insights for {current_date.strftime('%B %d')}!"
                        hashtags = [f"#{theme.lower()}", f"#{platform}", "#socialmedia", "#content"]
                    else:
                        # Use actual content from CrewAI
                        content_entry = theme_content[post_id % len(theme_content)]
                        content = content_entry.get('content', f"Exciting {theme} insights!")
                        hashtags = content_entry.get('hashtags', [f"#{theme.lower()}", f"#{platform}"])

                    formatter = get_platform_formatter(platform)
                    formatted_content = formatter(content, hashtags)

                    # Schedule based on platform times
                    for time in POSTING_SCHEDULE[platform]:
                        calendar_data.append({
                            'Post ID': post_id,
                            'Date': current_date.strftime('%Y-%m-%d'),
                            'Time': time,
                            'Platform': platform.capitalize(),
                            'Theme': theme,
                            'Content': formatted_content,
                            'Hashtags': ', '.join(hashtags),
                            'Status': 'Scheduled'
                        })
                        post_id += 1

            current_date += timedelta(days=1)

        df = pd.DataFrame(calendar_data)
        df.to_csv('content_calendar.csv', index=False)
        logger.info(f"Content calendar generated with {len(calendar_data)} posts")
        return df

    except Exception as e:
        logger.error(f"Error generating content calendar: {e}")
        return None

def _parse_crew_content(crew_output):
    """Parse content from CrewAI output"""
    # This is a simplified parser - in production, you'd parse the actual CrewAI task outputs
    content_by_theme = {}
    try:
        # Placeholder parsing logic - would need to be adapted to actual CrewAI output format
        for theme in CONTENT_THEMES:
            content_by_theme[theme] = [
                {
                    'content': f"AI-generated content for {theme}",
                    'hashtags': [f"#{theme.lower()}", "#AI", "#Tech"]
                }
            ]
        return content_by_theme
    except Exception as e:
        logger.warning(f"Failed to parse CrewAI output: {e}")
        return {}

def _generate_sample_content():
    """Generate sample content as fallback"""
    content_by_theme = {}
    for theme in CONTENT_THEMES:
        content_by_theme[theme] = [
            {
                'content': f"Exciting {theme} insights and trends!",
                'hashtags': [f"#{theme.lower()}", "#socialmedia", "#content"]
            }
        ]
    return content_by_theme

if __name__ == "__main__":
    calendar = generate_content_calendar()
    if calendar is not None:
        print("Content calendar generated and saved to content_calendar.csv")
        print(calendar.head())
    else:
        print("Failed to generate content calendar")
