import pandas as pd
from datetime import datetime, timedelta
from config import CONTENT_THEMES, PLATFORMS, POSTING_SCHEDULE
from platforms import get_platform_formatter

def generate_content_calendar():
    """Generate a month's worth of content calendar"""
    start_date = datetime.now()
    end_date = start_date + timedelta(days=30)

    calendar_data = []

    current_date = start_date
    post_id = 1

    while current_date <= end_date:
        for theme in CONTENT_THEMES:
            for platform in PLATFORMS:
                # Generate sample content (in a real scenario, this would come from agents)
                content = f"Exciting {theme} insights for {current_date.strftime('%B %d')}!"
                hashtags = [f"#{theme.lower()}", f"#{platform}", "#socialmedia", "#content"]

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
                        'Hashtags': ', '.join(hashtags)
                    })
                    post_id += 1

        current_date += timedelta(days=1)

    df = pd.DataFrame(calendar_data)
    df.to_csv('content_calendar.csv', index=False)
    return df

if __name__ == "__main__":
    calendar = generate_content_calendar()
    print("Content calendar generated and saved to content_calendar.csv")
    print(calendar.head())
