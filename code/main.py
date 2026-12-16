from apache_parser import parse_apache_log
from auth_parser import parse_auth_log
from correlation_engine import detect_bruteforce
from timeline_builder import build_timeline
import json

apache_events = parse_apache_log("../logs/apache_access.log")
auth_events = parse_auth_log("../logs/auth.log")

suspicious_ips = detect_bruteforce(auth_events)
timeline = build_timeline(apache_events)

report = {
    "suspicious_ips": suspicious_ips,
    "Attack_Type":"Brute_Force",
    "total_events": len(timeline)
}

with open("../code/report.json", "w") as f:
    json.dump(report, f, indent=4)

print("Analysis completed successfully.")
