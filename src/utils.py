from datetime import datetime, timezone
from calendar import monthrange

# Get current time in ISO 8601 format
def get_time():
    now_utc = datetime.now(timezone.utc)
    iso_string = now_utc.isoformat()
    timestamp_str = iso_string.split('.')[0] + "Z"
    return timestamp_str


# Get CWL start date
def get_cwl_date():
    now_utc = datetime.now(timezone.utc)
    
    if now_utc.day > 9:
        # Next month
        if now_utc.month == 12:
            target_date = datetime(now_utc.year + 1, 1, 1, tzinfo=timezone.utc)
        else:
            target_date = datetime(now_utc.year, now_utc.month + 1, 1, tzinfo=timezone.utc)
    else:
        # This month
        target_date = datetime(now_utc.year, now_utc.month, 1, tzinfo=timezone.utc)
    
    return target_date.isoformat().split('.')[0] + "Z"


# Get Clan Games start date
def get_clan_games_date():
    now_utc = datetime.now(timezone.utc)
    
    if now_utc.day > 28:
        # Next month
        if now_utc.month == 12:
            target_date = datetime(now_utc.year + 1, 1, 22, tzinfo=timezone.utc)
        else:
            target_date = datetime(now_utc.year, now_utc.month + 1, 22, tzinfo=timezone.utc)
    else:
        # This month
        target_date = datetime(now_utc.year, now_utc.month, 22, tzinfo=timezone.utc)
    
    return target_date.isoformat().split('.')[0] + "Z"
