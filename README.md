# CrewAI Social Media Manager

A multi-agent system built with CrewAI that automates social media content creation, scheduling, and engagement tracking across multiple platforms.

## Features

### Core Features
- **Content Creator Agent**: Generates engaging post ideas and creates platform-specific content
- **Hashtag Researcher Agent**: Researches trending and relevant hashtags for posts
- **Scheduling Agent**: Optimizes posting times and schedules content across platforms
- **Analytics Agent**: Tracks engagement metrics and provides performance insights

### Platform Support
- Twitter/X (with character limits and formatting)
- LinkedIn (professional networking posts)
- Instagram (captions with hashtag optimization)

### Content Pipeline
1. Generate post ideas based on themes
2. Create platform-specific content
3. Research and add relevant hashtags
4. Schedule posts at optimal times
5. Track engagement and analyze performance

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in a `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key
   TWITTER_API_KEY=your_twitter_api_key
   TWITTER_API_SECRET=your_twitter_api_secret
   TWITTER_ACCESS_TOKEN=your_twitter_access_token
   TWITTER_ACCESS_TOKEN_SECRET=your_twitter_access_token_secret
   LINKEDIN_EMAIL=your_linkedin_email
   LINKEDIN_PASSWORD=your_linkedin_password
   INSTAGRAM_USERNAME=your_instagram_username
   INSTAGRAM_PASSWORD=your_instagram_password
   ```

## Usage

### Running the Full System
```bash
python main.py
```

### Generating Content Calendar
```bash
python generate_calendar.py
```

### Generating Performance Reports
```bash
python generate_reports.py
```

## Project Structure

```
├── agents.py              # Agent definitions
├── tasks.py               # Task definitions
├── main.py                # Main crew execution
├── config.py              # Configuration and API keys
├── platforms.py           # Platform-specific formatting
├── generate_calendar.py   # Content calendar generator
├── generate_reports.py    # Performance reports generator
├── requirements.txt       # Python dependencies
├── README.md              # This documentation
├── content_calendar.csv   # Generated content calendar
├── performance_report.csv # Performance metrics
├── agent_collaboration_report.csv # Agent collaboration data
└── performance_charts.png # Performance visualizations
```

## Deliverables

- **Multi-agent system**: Complete CrewAI implementation with 4 specialized agents
- **Content calendar**: 1 month's worth of scheduled posts across all platforms
- **Performance reports**: Engagement metrics and analytics
- **Agent documentation**: Detailed setup and usage guide

## Agent Roles and Responsibilities

### Content Creator Agent
- Generates creative post ideas
- Creates platform-specific content
- Ensures content quality and engagement potential

### Hashtag Researcher Agent
- Identifies trending hashtags
- Researches relevant keywords
- Optimizes hashtag selection for each platform

### Scheduling Agent
- Analyzes optimal posting times
- Creates cross-platform posting schedules
- Considers audience behavior patterns

### Analytics Agent
- Monitors post performance
- Tracks engagement metrics
- Provides actionable insights for improvement

## Configuration

The system is highly configurable through `config.py`:
- Content themes
- Supported platforms
- Posting schedules
- API credentials

## Evaluation Criteria

- **Functionality (40%)**: Working automation and agent collaboration
- **Content Quality (25%)**: Engaging and platform-appropriate posts
- **Agent Design (20%)**: Clear roles and effective task delegation
- **Documentation (15%)**: Comprehensive setup and usage guides

## Technologies Used

- **CrewAI**: Multi-agent framework
- **OpenAI GPT-4**: Language model for content generation
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Data visualization
- **Tweepy**: Twitter API integration
- **LinkedIn API**: LinkedIn integration
- **Instabot**: Instagram automation

## Future Enhancements

- Image generation integration
- Competitor analysis features
- Real-time trend monitoring
- Automated response systems
- Advanced analytics dashboard
