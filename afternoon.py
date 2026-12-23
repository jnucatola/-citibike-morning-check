"""Weekday Butler St & Nevins St report using the shared live-data checker."""
import check

def main():
    feeds = check.load_feeds()
    matches = [s for s in feeds[0] if s.get("name") == "Butler St & Nevins St"]
    if len(matches) != 1:
        raise RuntimeError("Could not uniquely locate Butler St & Nevins St")
    station = matches[0]
    check.STATION_ID = str(station["station_id"])
    check.STATION_NAME = station["name"]
    check.DEFAULT_LAT = float(station["lat"])
    check.DEFAULT_LON = float(station["lon"])
    check.load_feeds = lambda: feeds
    original_report = check.report_md
    check.report_md = lambda *args: original_report(*args).replace("morning report", "afternoon report")
    check.main()

if __name__ == "__main__":
    main()
