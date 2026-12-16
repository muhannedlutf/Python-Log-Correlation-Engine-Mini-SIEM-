def parse_auth_log(file_path):
    failed_events = []
    with open(file_path, 'r') as f:
        for line in f:
            if "Failed password" in line:
                parts = line.split()
                failed_events.append({
                    "ip": parts[-4],
                    "event": "Failed Login"
                })
    return failed_events
