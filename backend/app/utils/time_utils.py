"""Utility functions for time conversion."""
from datetime import datetime, timezone


def unix_to_utc(unix_timestamp: int) -> datetime:
    """Convert Unix timestamp to UTC datetime."""
    return datetime.fromtimestamp(int(unix_timestamp), tz=timezone.utc)


def utc_to_unix(dt: datetime) -> int:
    """Convert UTC datetime to Unix timestamp."""
    return int(dt.timestamp())

