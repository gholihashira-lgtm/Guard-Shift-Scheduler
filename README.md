# Guard Shift Scheduler (سیستم مدیریت شیفت نگهبانی)

A Python-based automated scheduling system designed to manage and allocate shifts for security guards over a 30-day period. It handles workdays, weekend holidays, and generates a structured CSV report.

## Features
* **Automated ID Generation:** Dynamically generates unique random IDs for guards.
* **Shift Allocation:** Automatically assigns guards to Morning, Evening, Full Day, and Night shifts.
* **Holiday Management:** Detects weekends (Thursdays and Fridays) and automatically adjusts shift types.
* **CSV Export:** Generates a comprehensive `guard-shift-scheduler.csv` file containing data logs, timestamps, daily schedules, and individual guard statistics.

## Requirements
* Python 3.x
* Built-in libraries: `os`, `random`, `csv`, `datetime`

## How to Run
Run the main script and enter the number of guards when prompted:
```bash
python Negahban.py
