from datetime import datetime
from zoneinfo import ZoneInfo

def main():
    print("Japan Proxy Intelligence")
    print("System started successfully.")
    print("Japan Time:", datetime.now(ZoneInfo("Asia/Tokyo")))

if __name__ == "__main__":
    main()
