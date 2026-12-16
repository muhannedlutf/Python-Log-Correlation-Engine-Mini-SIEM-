# Python Log Correlation Engine (Mini SIEM)

A small Python-based defensive security project that parses sample Apache access logs and Linux authentication logs, identifies repeated failed SSH login attempts by source IP, builds a chronological timeline from Apache events, and exports findings as JSON.

## Project purpose

The project demonstrates how correlating security logs can help identify repeated unauthorized login attempts that may indicate a brute-force attack.

## Current capabilities

- Parse Apache access-log entries and extract the source IP, timestamp, HTTP method, and status code.
- Parse Linux `auth.log` entries containing `Failed password` and extract the source IP.
- Flag source IPs with at least five failed authentication events.
- Sort parsed Apache events by timestamp to create a timeline.
- Export a JSON report containing suspicious IP addresses, an attack-type label, and an event count.

## Project structure

```text
.
├── code/
│   ├── apache_parser.py
│   ├── auth_parser.py
│   ├── correlation_engine.py
│   ├── main.py
│   ├── timeline_builder.py
│   └── report.json
├── logs/
│   ├── apache_access.log
│   └── auth.log
├── Documentation/
│   ├── Mini SIEM.pdf
│   └── Mini SIEM.docx
├── Screenshots/
└── README.md
```

## Requirements

- Python 3
- No third-party Python packages are required by the supplied source files; the implementation uses Python standard-library modules.

## Run

The current `main.py` uses relative paths such as `../logs/...`. Run it from the `code` directory:

```bash
cd code
python main.py
```

The script writes the generated report to `code/report.json`.

## Methodology

1. Prepare sample Apache access logs and Linux authentication logs.
2. Parse the log entries and extract relevant fields.
3. Count failed authentication events by source IP.
4. Flag IP addresses that meet the configured threshold (default: 5).
5. Sort Apache events chronologically.
6. Export the analysis result as a JSON report.

## Scope and implementation notes

This repository reflects the supplied project files. The current implementation is a basic demonstration, not a production SIEM.

- The Apache parser currently handles the supplied Apache-style sample format; Nginx support is not implemented as a separate parser.
- The brute-force rule uses a count threshold and does not currently enforce a time window.
- The timeline is built from parsed Apache events; authentication events are used for the failed-login count.
- The supplied code should be tested with additional log formats before being used beyond the included examples.

## Possible future improvements

- Add real-time log monitoring.
- Add email alerts and a visualization dashboard.
- Support Windows Event Logs.
- Add time-window-based correlation and broader log-format handling.

## Documentation

See `Documentation/Mini SIEM.pdf` for the project report and methodology. The editable Word document is also included.
