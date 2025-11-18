import threading
import time
import sys
from crewai import Crew, Process
from agents import content_creator, hashtag_researcher, scheduler, analytics_agent
from tasks import (
    generate_ideas_task, create_content_task, research_hashtags_task,
    schedule_posts_task, post_content_task, track_engagement_task,
    schedule_posts, run_scheduler
)
from config import logger

def run_social_media_manager():
    """Run the complete social media management pipeline"""
    try:
        # Create the crew with updated tasks
        crew = Crew(
            agents=[content_creator, hashtag_researcher, scheduler, analytics_agent],
            tasks=[
                generate_ideas_task,
                create_content_task,
                research_hashtags_task,
                schedule_posts_task,
                post_content_task,
                track_engagement_task
            ],
            verbose=True,
            process=Process.sequential
        )

        # Run the crew to generate content and schedule
        logger.info("Starting CrewAI pipeline...")
        result = crew.kickoff()
        logger.info("CrewAI pipeline completed successfully")

        # Set up scheduling based on the results
        if schedule_posts(result):
            logger.info("Posts scheduled successfully")
        else:
            logger.error("Failed to schedule posts")

        return result

    except Exception as e:
        logger.error(f"Error in social media manager: {e}")
        return None

def run_continuous_scheduler():
    """Run the scheduler in a separate thread for continuous operation"""
    try:
        scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        scheduler_thread.start()
        logger.info("Scheduler thread started")
        return scheduler_thread
    except Exception as e:
        logger.error(f"Error starting scheduler thread: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "web":
        # Run web application
        from app import app
        print("Starting CrewAI Social Media Manager Web Application...")
        print("Open your browser to http://localhost:5000")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        # Run the main pipeline
        result = run_social_media_manager()
        print("CrewAI Social Media Manager Results:")
        print(result)

        # Start continuous scheduler for timed posts
        print("\nStarting continuous scheduler for timed posts...")
        scheduler_thread = run_continuous_scheduler()

        if scheduler_thread:
            print("Scheduler is running. Posts will be published at scheduled times.")
            print("Press Ctrl+C to stop.")

            try:
                # Keep main thread alive
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\nStopping scheduler...")
                # The daemon thread will stop automatically
        else:
            print("Failed to start scheduler.")
