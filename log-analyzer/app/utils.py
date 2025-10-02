import matplotlib.pyplot as plt
import pandas as pd
from io import BytesIO
import base64

def plot_level_counts(df: pd.DataFrame) -> str:
    """生成日志级别统计图，返回 base64 编码的 PNG"""
    counts = df["level"].value_counts()
    plt.figure(figsize=(6,4))
    counts.plot(kind="bar", title="日志级别分布")
    plt.xlabel("Level")
    plt.ylabel("Count")
    buf = BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")

def plot_error_trend(df: pd.DataFrame) -> str:
    """生成错误趋势图，返回 base64 编码的 PNG"""
    error_df = df[df["level"] == "ERROR"]
    if error_df.empty:
        return None
    trend = error_df.set_index("time").resample("1min").count()["message"]
    plt.figure(figsize=(6,4))
    trend.plot(title="每分钟错误数")
    plt.xlabel("Time")
    plt.ylabel("Error Count")
    buf = BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")
