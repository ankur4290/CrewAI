import unittest
import pytest
import pandas as pd
from datetime import datetime
from config import CONTENT_THEMES, PLATFORMS, POSTING_SCHEDULE
from platforms import format_twitter_content, format_linkedin_content, format_instagram_content, get_platform_formatter
from generate_calendar import generate_content_calendar, _parse_crew_content, _generate_sample_content
from generate_reports import generate_performance_reports, generate_agent_collaboration_report
from agents import post_to_twitter, post_to_linkedin, post_to_instagram

class TestPlatforms(unittest.TestCase):
    """Test platform-specific formatting functions"""

    def test_format_twitter_content(self):
        content = "This is a test tweet"
        hashtags = ["#test", "#twitter", "#socialmedia"]
        formatted = format_twitter_content(content, hashtags)
        assert len(formatted) <= 240  # Twitter character limit
        assert "#test" in formatted
        assert "#twitter" in formatted

    def test_format_linkedin_content(self):
        content = "This is a LinkedIn post"
        hashtags = ["#professional", "#networking"]
        formatted = format_linkedin_content(content, hashtags)
        assert content in formatted
        assert "\n\n#professional #networking" in formatted

    def test_format_instagram_content(self):
        content = "This is an Instagram caption"
        hashtags = ["#photo", "#instagram", "#content"] * 10  # Many hashtags
        formatted = format_instagram_content(content, hashtags)
        assert len(formatted) <= 2200  # Instagram limit
        assert content in formatted

    def test_get_platform_formatter(self):
        twitter_formatter = get_platform_formatter('twitter')
        linkedin_formatter = get_platform_formatter('linkedin')
        instagram_formatter = get_platform_formatter('instagram')

        assert twitter_formatter == format_twitter_content
        assert linkedin_formatter == format_linkedin_content
        assert instagram_formatter == format_instagram_content

class TestCalendarGeneration(unittest.TestCase):
    """Test content calendar generation"""

    def test_generate_sample_content(self):
        sample_content = _generate_sample_content()
        self.assertIsInstance(sample_content, dict)
        self.assertEqual(len(sample_content), len(CONTENT_THEMES))
        for theme in CONTENT_THEMES:
            self.assertIn(theme, sample_content)
            self.assertIsInstance(sample_content[theme], list)
            self.assertGreater(len(sample_content[theme]), 0)

    def test_parse_crew_content(self):
        # Test with mock crew output
        mock_output = "Some CrewAI output"
        parsed = _parse_crew_content(mock_output)
        self.assertIsInstance(parsed, dict)
        # Should handle parsing gracefully even with mock data

    def test_generate_content_calendar(self):
        calendar = generate_content_calendar()
        self.assertIsNotNone(calendar)
        self.assertIsInstance(calendar, pd.DataFrame)
        self.assertGreater(len(calendar), 0)

        required_columns = ['Post ID', 'Date', 'Time', 'Platform', 'Theme', 'Content', 'Hashtags']
        for col in required_columns:
            self.assertIn(col, calendar.columns)

class TestReports(unittest.TestCase):
    """Test report generation"""

    def test_generate_performance_reports(self):
        df = generate_performance_reports()
        self.assertIsInstance(df, pd.DataFrame)
        self.assertGreater(len(df), 0)

        required_columns = ['Date', 'Platform', 'Likes', 'Shares', 'Comments', 'Impressions', 'Engagement Rate']
        for col in required_columns:
            self.assertIn(col, df.columns)

        # Check data types and ranges
        self.assertEqual(df['Likes'].dtype, 'int64')
        self.assertIn(df['Engagement Rate'].dtype, ['float64', 'int64'])
        self.assertTrue(all(df['Engagement Rate'] >= 0))
        self.assertTrue(all(df['Engagement Rate'] <= 100))

    def test_generate_agent_collaboration_report(self):
        report = generate_agent_collaboration_report()
        self.assertIsNotNone(report)
        self.assertIsInstance(report, pd.DataFrame)
        self.assertEqual(len(report), 4)  # Four agents

        required_columns = ['Agent', 'Tasks Completed', 'Collaboration Score', 'Efficiency Rating']
        for col in required_columns:
            self.assertIn(col, report.columns)

class TestAPIPosting(unittest.TestCase):
    """Test API posting functions (mocked to avoid actual posting)"""

    def test_post_to_twitter_mock(self):
        # This would normally post, but we'll test the structure
        # In real testing, you'd mock the tweepy client
        self.assertTrue(callable(post_to_twitter))

    def test_post_to_linkedin_mock(self):
        # Test the function exists and is callable
        self.assertTrue(callable(post_to_linkedin))

    def test_post_to_instagram_mock(self):
        # Test the function exists and is callable
        self.assertTrue(callable(post_to_instagram))

class TestConfiguration(unittest.TestCase):
    """Test configuration validation"""

    def test_content_themes(self):
        self.assertIsInstance(CONTENT_THEMES, list)
        self.assertGreater(len(CONTENT_THEMES), 0)
        self.assertTrue(all(isinstance(theme, str) for theme in CONTENT_THEMES))

    def test_platforms(self):
        self.assertIsInstance(PLATFORMS, list)
        self.assertGreater(len(PLATFORMS), 0)
        self.assertTrue(all(isinstance(platform, str) for platform in PLATFORMS))

    def test_posting_schedule(self):
        self.assertIsInstance(POSTING_SCHEDULE, dict)
        for platform in PLATFORMS:
            self.assertIn(platform, POSTING_SCHEDULE)
            self.assertIsInstance(POSTING_SCHEDULE[platform], list)
            self.assertGreater(len(POSTING_SCHEDULE[platform]), 0)

if __name__ == "__main__":
    pytest.main([__file__])
