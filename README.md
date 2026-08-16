# Log Analyzer



## Overview



This project is a Python application that parses raw application log data and converts it into structured data for analysis.



The application uses regular expressions to extract four fields from each log entry:



* Date

* Time

* Log level

* Message



The extracted data is stored in a pandas DataFrame, exported to a CSV file, and summarized by log level.




## Project Structure

```text
log-analyzer/
├── data/
│   ├── raw/
│   │   └── logs.txt          # Original raw log data
│   └── processed/
│       └── logs.csv          # Structured results produced by the application
├── outputs/                  # Folder reserved for additional output files
├── src/                      # Contains the Python source code
│   ├── __init__.py           # Marks src as a Python package
│   ├── main.py               # Runs the application
│   └── parser.py             # Contains the log-parsing logic
├── tests/                    # Folder reserved for automated tests
├── .gitignore                # Specifies files and folders Git should not track
├── requirements.txt          # Lists the Python packages and dependencies required
└── README.md                 # Explains the project, its structure, setup, and usage
```



## Technologies



* Python

* Regular Expressions (Regex)

* pandas

* Git



## How It Works



The application follows this process:



```text

Raw log file

   ↓

Regex parsing

   ↓

Structured data

   ↓

pandas DataFrame

   ↓

CSV export

   ↓

Log-level statistics

```



The parser extracts the following fields:



| Field     | Description                     |
| --------- | ------------------------------- |
| `date`    | Date of the log entry           |
| `time`    | Time of the log entry           |
| `level`   | Log severity level              |
| `message` | Description of the logged event |



## Setup



Create and activate the project's virtual environment, then install the required dependencies:



```bash

pip install -r requirements.txt

```



## Running the Application



From the project root, run:



```bash

python src/main.py

```



The application reads the raw log file, parses the entries, creates a DataFrame, and exports the structured data to:



```text

data/processed/logs.csv

```



It also prints:



* Total number of log entries

* Number of `INFO` entries

* Number of `WARNING` entries

* Number of `ERROR` entries



## Example Output



For the sample dataset, the application produces:



```text

Total entries: 8

INFO count: 3

WARNING count: 2

ERROR count: 3

```



The resulting DataFrame contains 8 records and 4 columns:



```text

        date      time    level                      message

0  2026-08-08  08:15:10     INFO          User john logged in

1  2026-08-08  08:20:35    ERROR   Database connection failed

2  2026-08-08  08:21:11  WARNING               Low disk space

3  2026-08-08  08:25:00     INFO  File processed successfully

4  2026-08-08  08:30:18    ERROR                  API timeout

5  2026-08-08  08:33:40     INFO         User mary logged out

6  2026-08-08  08:35:05  WARNING            High memory usage

7  2026-08-08  08:40:19    ERROR          Invalid credentials

```



## Project Status



The application successfully parses the sample log file, creates structured data, exports the results to CSV, and calculates basic log-level statistics.



