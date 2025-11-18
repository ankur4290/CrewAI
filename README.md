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

   # Twitter OAuth 1.0a tokens (get from Twitter Developer Portal)
   TWITTER_API_KEY=your_twitter_api_key
   TWITTER_API_SECRET=your_twitter_api_secret
   TWITTER_ACCESS_TOKEN=your_twitter_access_token
   TWITTER_ACCESS_TOKEN_SECRET=your_twitter_access_token_secret

   # LinkedIn OAuth 2.0 tokens (use official LinkedIn API)
   LINKEDIN_ACCESS_TOKEN=your_linkedin_access_token
   LINKEDIN_CLIENT_ID=your_linkedin_client_id

   # Instagram Basic Display API tokens (limited functionality)
   INSTAGRAM_ACCESS_TOKEN=your_instagram_access_token
   INSTAGRAM_USER_ID=your_instagram_user_id
   ```

### API Setup Instructions

#### Twitter/X API
1. Go to [Twitter Developer Portal](https://developer.twitter.com/)
2. Create a new app or use existing one
3. Generate OAuth 1.0a tokens (API Key, API Secret, Access Token, Access Token Secret)
4. Enable write permissions for posting

#### LinkedIn API
1. Go to [LinkedIn Developer Network](https://developer.linkedin.com/)
2. Create an app with UGC (User Generated Content) permissions
3. Get OAuth 2.0 access token with `w_member_social` scope
4. Use the official LinkedIn API (not the unofficial linkedin-api library)

#### Instagram API
1. Use Instagram Basic Display API for basic functionality
2. Note: For posting capabilities, you'll need Instagram Graph API (Business account required)
3. Get access token and user ID from Meta Developer Console

**Security Note**: Never commit API keys to version control. Use environment variables and the `.env` file.

## Usage

### Web Interface (Recommended)
```bash
python main.py web
```
Then open your browser to `http://localhost:5000`

### Command Line Interface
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

## Web Interface Features

- **Dashboard**: Overview of posts, quick actions, and system status
- **Content Generation**: Generate new content using CrewAI agents
- **Post Scheduling**: Schedule posts across multiple platforms
- **Analytics**: View performance metrics and engagement data
- **User Management**: Register/login system for multi-user support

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

- **CrewAI**: Multi-agent framework for orchestrating AI agents
- **OpenAI GPT-4**: Language model for content generation and analysis
- **Pandas**: Data manipulation and analysis for reports
- **Matplotlib**: Data visualization for performance charts
- **Tweepy**: Official Twitter/X API client for posting and analytics
- **LinkedIn API**: Official LinkedIn API for professional networking posts
- **Instagram Basic Display API**: Instagram API for basic media access
- **Schedule**: Library for timed task execution
- **OAuth Libraries**: Secure authentication for social media APIs
- **Pytest**: Unit testing framework for code reliability

## Future Enhancements

- Image generation integration
- Competitor analysis features
- Real-time trend monitoring
- Automated response systems
- Advanced analytics dashboard
