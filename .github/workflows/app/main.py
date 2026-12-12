import platform
from datetime import datetime


def get_system_info() -> dict:
    """Return the current date, time, and the platform the app is running on."""
    now = datetime.now()
    return {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "platform": platform.system(),
        "platform_details": platform.platform(),
    }


if __name__ == "__main__":
    info = get_system_info()
    print(f"Date: {info['date']}")
    print(f"Time: {info['time']}")
    print(f"Platform: {info['platform']} ({info['platform_details']})")
