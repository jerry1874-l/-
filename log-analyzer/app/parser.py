import re
import pandas as pd

LOG_PATTERN = re.compile(
    r'(?P<time>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(?P<level>[A-Z]+)\] (?P<message>.*)'
)

def parse_log(file_path: str) -> pd.DataFrame:
    """解析日志文件，返回 DataFrame"""
    records = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            match = LOG_PATTERN.match(line.strip())
            if match:
                records.append(match.groupdict())
    df = pd.DataFrame(records)
    if not df.empty:
        df["time"] = pd.to_datetime(df["time"])
    return df
