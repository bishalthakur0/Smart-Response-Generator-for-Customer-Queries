import logging
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

# Configure logging
logger = logging.getLogger(__name__)

# Initialize rate limiter
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["100 per day", "30 per hour"],
    storage_uri="memory://",  # Can be changed to Redis for production
    strategy="fixed-window"
)

# Log rate limit hits
@limiter.request_filter
def log_rate_limit_hit():
    """Log when a rate limit is hit"""
    was_limited = getattr(request, 'limited', False)
    if was_limited:
        logger.warning(f"Rate limit exceeded for IP: {get_remote_address()}")
    return False  # Always apply rate limiting