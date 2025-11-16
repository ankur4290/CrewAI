import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timedelta

def generate_performance_reports():
    """Generate sample performance reports"""
    # Simulate engagement data
    dates = pd.date_range(start=datetime.now() - timedelta(days=30), end=datetime.now(), freq='D')
    platforms = ['Twitter', 'LinkedIn', 'Instagram']

    report_data = []
    for date in dates:
        for platform in platforms:
            likes = np.random.randint(10, 100)
            shares = np.random.randint(1, 20)
            comments = np.random.randint(0, 10)
            impressions = np.random.randint(100, 1000)

            report_data.append({
                'Date': date.strftime('%Y-%m-%d'),
                'Platform': platform,
                'Likes': likes,
                'Shares': shares,
                'Comments': comments,
                'Impressions': impressions,
                'Engagement Rate': round((likes + shares + comments) / impressions * 100, 2)
            })

    df = pd.DataFrame(report_data)
    df.to_csv('performance_report.csv', index=False)

    # Generate visualizations
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    # Engagement by platform
    platform_engagement = df.groupby('Platform')['Engagement Rate'].mean()
    platform_engagement.plot(kind='bar', ax=axes[0,0], title='Average Engagement Rate by Platform')

    # Total likes over time
    df.groupby('Date')['Likes'].sum().plot(ax=axes[0,1], title='Total Likes Over Time')

    # Impressions by platform
    platform_impressions = df.groupby('Platform')['Impressions'].sum()
    platform_impressions.plot(kind='pie', ax=axes[1,0], title='Total Impressions by Platform', autopct='%1.1f%%')

    # Engagement rate trend
    df.groupby('Date')['Engagement Rate'].mean().plot(ax=axes[1,1], title='Average Engagement Rate Trend')

    plt.tight_layout()
    plt.savefig('performance_charts.png')
    plt.close()

    return df

def generate_agent_collaboration_report():
    """Generate a report showing agent collaboration"""
    collaboration_data = {
        'Agent': ['Content Creator', 'Hashtag Researcher', 'Scheduler', 'Analytics'],
        'Tasks Completed': [25, 20, 15, 10],
        'Collaboration Score': [95, 88, 92, 90],
        'Efficiency Rating': ['High', 'Medium', 'High', 'High']
    }

    df = pd.DataFrame(collaboration_data)
    df.to_csv('agent_collaboration_report.csv', index=False)

    return df

if __name__ == "__main__":
    performance_report = generate_performance_reports()
    collaboration_report = generate_agent_collaboration_report()

    print("Performance reports generated:")
    print("- performance_report.csv")
    print("- performance_charts.png")
    print("- agent_collaboration_report.csv")
