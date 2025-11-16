def format_twitter_content(content, hashtags):
    """Format content for Twitter/X"""
    formatted_content = content[:240]  # Twitter character limit
    if hashtags:
        formatted_content += " " + " ".join(hashtags[:5])  # Add up to 5 hashtags
    return formatted_content

def format_linkedin_content(content, hashtags):
    """Format content for LinkedIn"""
    formatted_content = content
    if hashtags:
        formatted_content += "\n\n" + " ".join(hashtags[:10])  # Add hashtags at the end
    return formatted_content

def format_instagram_content(content, hashtags):
    """Format content for Instagram"""
    formatted_content = content[:2200]  # Instagram caption limit
    if hashtags:
        formatted_content += "\n\n" + " ".join(hashtags[:30])  # Instagram allows many hashtags
    return formatted_content

def get_platform_formatter(platform):
    """Get the appropriate formatter function for a platform"""
    formatters = {
        'twitter': format_twitter_content,
        'linkedin': format_linkedin_content,
        'instagram': format_instagram_content
    }
    return formatters.get(platform.lower())
