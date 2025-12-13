from django import template
import re

register = template.Library()

@register.filter
def youtube_id(url):
    """
    Extract the YouTube video ID from the URL.
    """
    regex = r"(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})"
    match = re.search(regex, url)
    return match.group(1) if match else None
