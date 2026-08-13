import re
import pandas as pd

def parse_logs():
    pattern = r"((?:\d{1,4}(?:-\d{2})+))[\ ]((?:\d{1,2}(?::\d{2})+))[\ ](INFO|WARNING|ERROR)[\ ]([a-záéíóúñ ]+)(?=\n)"

    with open("data/raw/logs.txt", "r", encoding="utf-8") as file:
        text = file.read()

    matches = re.findall(pattern, text, re.IGNORECASE | re.MULTILINE)

    df = pd.DataFrame(matches, columns=["date", "time", "level", "message"])

    return df