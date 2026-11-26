"""
Redis Cache & Real-time State Service for Portfolio Engine
Supports production Redis with transparent in-memory fallback.
"""

import os
import json
import time
import logging

logger = logging.getLogger("portfolio.cache")

# In-memory fallback storage
_memory_cache = {}
_memory_views = 0
_memory_messages = []
_memory_rate_limits = {}

_redis_client = None
_redis_available = None


def get_redis():
    """Obtain or initialize the Redis connection with fallback tolerance."""
    global _redis_client, _redis_available
    if _redis_client is not None:
        return _redis_client if _redis_available else None

    redis_url = os.environ.get("REDIS_URL", "redis://127.0.0.1:6379/0")
    try:
        import redis
        client = redis.from_url(
            redis_url,
            socket_timeout=2,
            socket_connect_timeout=2,
            decode_responses=True,
            protocol=2
        )
        client.ping()
        _redis_client = client
        _redis_available = True
        logger.info("Connected to Redis at %s", redis_url)
        return _redis_client
    except Exception as exc:
        _redis_available = False
        _redis_client = None
        logger.warning("Redis unavailable (%s). Falling back to in-memory store.", exc)
        return None


def is_redis_available():
    """Return True if active Redis connection is healthy."""
    client = get_redis()
    if client is None:
        return False
    try:
        client.ping()
        return True
    except Exception:
        return False


def increment_views():
    """Increment and return cumulative page view counter."""
    global _memory_views
    client = get_redis()
    if client:
        try:
            return client.incr("bcm:views:total")
        except Exception as e:
            logger.error("Redis incr error: %s", e)
    _memory_views += 1
    return _memory_views


def get_total_views():
    """Fetch current cumulative view count."""
    client = get_redis()
    if client:
        try:
            val = client.get("bcm:views:total")
            return int(val) if val else 0
        except Exception as e:
            logger.debug("Redis get_total_views: %s", e)
    return _memory_views


def cache_get(key):
    """Retrieve JSON-deserialized object from cache."""
    client = get_redis()
    full_key = f"bcm:cache:{key}"
    if client:
        try:
            val = client.get(full_key)
            if val:
                return json.loads(val)
        except Exception as e:
            logger.error("Redis cache_get error: %s", e)

    # In-memory fallback with TTL check
    entry = _memory_cache.get(key)
    if entry:
        val, expiry = entry
        if expiry is None or expiry > time.time():
            return val
        else:
            del _memory_cache[key]
    return None


def cache_set(key, value, timeout=300):
    """Save serializable object to cache with expiration in seconds."""
    full_key = f"bcm:cache:{key}"
    payload = json.dumps(value)
    client = get_redis()
    if client:
        try:
            client.setex(full_key, timeout, payload)
            return True
        except Exception as e:
            logger.error("Redis cache_set error: %s", e)

    # In-memory fallback
    expiry = time.time() + timeout if timeout else None
    _memory_cache[key] = (value, expiry)
    return True


def check_rate_limit(ip, max_requests=5, window_seconds=60):
    """
    Check if IP has exceeded submission limit within time window.
    Returns (is_allowed, remaining_attempts).
    """
    key = f"bcm:rate_limit:{ip}"
    client = get_redis()
    if client:
        try:
            current = client.incr(key)
            if current == 1:
                client.expire(key, window_seconds)
            remaining = max(0, max_requests - current)
            return (current <= max_requests, remaining)
        except Exception as e:
            logger.error("Redis rate-limit error: %s", e)

    # Memory fallback
    now = time.time()
    records = _memory_rate_limits.setdefault(ip, [])
    # purge old
    records = [t for t in records if t > now - window_seconds]
    _memory_rate_limits[ip] = records
    if len(records) >= max_requests:
        return (False, 0)
    records.append(now)
    return (True, max_requests - len(records))


def record_message(msg_dict):
    """Push new contact form message to Redis list (kept to last 50 entries)."""
    global _memory_messages
    payload = json.dumps(msg_dict)
    client = get_redis()
    if client:
        try:
            client.lpush("bcm:messages:recent", payload)
            client.ltrim("bcm:messages:recent", 0, 49)
            return True
        except Exception as e:
            logger.error("Redis record_message error: %s", e)

    _memory_messages.insert(0, msg_dict)
    _memory_messages = _memory_messages[:50]
    return True


def get_recent_messages_from_cache():
    """Retrieve recent inquiries cached in Redis."""
    client = get_redis()
    if client:
        try:
            items = client.lrange("bcm:messages:recent", 0, 49)
            if items:
                return [json.loads(x) for x in items]
        except Exception as e:
            logger.error("Redis get_recent_messages error: %s", e)
    return _memory_messages


def get_telemetry_stats():
    """Return consolidated telemetry dictionary for live API reporting."""
    connected = is_redis_available()
    views = get_total_views()
    return {
        "status": "online",
        "redis_connected": connected,
        "engine": "Flask + React 18 + Redis 8 + AJAX",
        "total_page_views": views,
        "active_cache": "redis" if connected else "memory_fallback",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
    }
