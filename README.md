# Threat Intelligence Checker

A Python tool that retrieves IP address metadata, analyzes network information, and stores lookup history for monitoring and investigation purposes.

The program performs IP lookups, identifies geographic and ISP information, classifies private/public IP addresses, and records results for future reference.

## Features

- Retrieves IP address information
- Displays country and region data
- Identifies ISP and organization details
- Detects private/internal IP ranges
- Logs lookups automatically
- Stores lookup history in CSV format
- Tracks total lookup count
- Flags unknown regions
- Creates persistent records between sessions

## Technologies

- Python
- requests
- CSV handling
- datetime
- File logging
- JSON parsing
- API integration

## Installation

Install required package:

```bash
py -3.14 -m pip install requests
```

Verify installation:

```bash
py -3.14 -m pip show requests
```

## How to Run

Run:

```bash
python threat_checker.py
```

Enter an IP address:

```txt
8.8.8.8
```

or:

```txt
1.1.1.1
```

The program retrieves metadata and records the lookup automatically.

## Example Output

===== RESULTS =====

IP:
8.8.8.8

Country:
United States

Region:
California

ISP:
Google LLC

Organization:
Google

STATUS:
Public IP

Lookup saved:
ip_history.csv

Total lookups:
3

## Generated Files

The tool automatically creates:

```txt
ip_history.csv
lookup_count.txt
```

Example CSV output:

```txt
Timestamp,IP,Country,ISP

2026-05-23 20:51:11,
8.8.8.8,
United States,
Google LLC
```

## Skills Demonstrated

- Python programming
- API integration
- JSON parsing
- CSV handling
- Logging and persistence
- Exception handling
- Networking concepts
- Threat analysis concepts
- Data collection and monitoring

## Project Purpose

This project was created to practice retrieving and analyzing network information while building experience with APIs, persistent logging, and basic threat intelligence workflows.
