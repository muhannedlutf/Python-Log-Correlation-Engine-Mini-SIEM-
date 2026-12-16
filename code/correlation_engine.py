from collections import Counter

def detect_bruteforce(events, threshold=5):
    counter = Counter([e['ip'] for e in events])
    return [ip for ip, count in counter.items() if count >= threshold]
