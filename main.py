from crewai import Crew, Process
from agents import content_creator, hashtag_researcher, scheduler, analytics_agent
from tasks import generate_ideas_task, create_content_task, research_hashtags_task, schedule_posts_task, track_engagement_task

def run_social_media_manager():
    # Create the crew
    crew = Crew(
        agents=[content_creator, hashtag_researcher, scheduler, analytics_agent],
        tasks=[generate_ideas_task, create_content_task, research_hashtags_task, schedule_posts_task, track_engagement_task],
        verbose=True,
        process=Process.sequential
    )

    # Run the crew
    result = crew.kickoff()

    return result

if __name__ == "__main__":
    result = run_social_media_manager()
    print("CrewAI Social Media Manager Results:")
    print(result)
