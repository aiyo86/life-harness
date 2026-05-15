"""
Helper functions for Life Harness System.
"""

import datetime
from typing import Optional


def now_utc() -> datetime.datetime:
    """Get current UTC datetime."""
    return datetime.datetime.now(datetime.timezone.utc)


def parse_datetime(value: Optional[str]) -> Optional[datetime.datetime]:
    """
    Parse a datetime string.

    Args:
        value: Datetime string (ISO format)

    Returns:
        datetime.datetime or None
    """
    if not value:
        return None

    try:
        return datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        return None


def format_datetime(value: Optional[datetime.datetime], format: str = "%Y-%m-%d %H:%M") -> Optional[str]:
    """
    Format a datetime object.

    Args:
        value: Datetime object
        format: Format string

    Returns:
        Formatted datetime string or None
    """
    if not value:
        return None

    return value.strftime(format)


def calculate_percentage(current: float, target: float) -> float:
    """
    Calculate percentage.

    Args:
        current: Current value
        target: Target value

    Returns:
        Percentage (0-100)
    """
    if target == 0:
        return 0.0

    return min(100.0, (current / target) * 100)


def truncate_text(text: str, max_length: int = 50, suffix: str = "...") -> str:
    """
    Truncate text to a maximum length.

    Args:
        text: Text to truncate
        max_length: Maximum length
        suffix: Suffix to add if truncated

    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text

    return text[:max_length - len(suffix)] + suffix


def sanitize_string(value: str) -> str:
    """
    Sanitize a string for safe storage.

    Args:
        value: String to sanitize

    Returns:
        Sanitized string
    """
    # Remove any null bytes
    return value.replace("\x00", "")


def validate_email(email: str) -> bool:
    """
    Validate an email address.

    Args:
        email: Email address to validate

    Returns:
        True if valid
    """
    import re

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_timezone(timezone: str) -> bool:
    """
    Validate a timezone string.

    Args:
        timezone: Timezone string (e.g., "UTC", "America/New_York")

    Returns:
        True if valid
    """
    try:
        import zoneinfo

        zoneinfo.ZoneInfo(timezone)
        return True
    except Exception:
        return False


def generate_color() -> str:
    """
    Generate a random hex color.

    Returns:
        Hex color string (e.g., "#FF5733")
    """
    import random

    return f"#{random.randint(0, 0xFFFFFF):06x}"
