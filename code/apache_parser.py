import re

def parse_apache_log(file_path):
    events = []
    pattern = r'(\d+\.\d+\.\d+\.\d+).*?\[(.*?)\].*?"(GET|POST).*?" (\d+)'
    with open(file_path, 'r') as f:
        for line in f:
            match = re.search(pattern, line)
            if match:
                events.append({
                    "ip": match.group(1),
                    "time": match.group(2),
                    "method": match.group(3),
                    "status": match.group(4)
                })
    return events
