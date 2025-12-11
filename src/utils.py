from datetime import datetime, timezone

# Get current time in ISO 8601 format
def get_time():
    now_utc = datetime.now(timezone.utc)
    iso_string = now_utc.isoformat()
    timestamp_str = iso_string.split('.')[0] + "Z"
    return timestamp_str
