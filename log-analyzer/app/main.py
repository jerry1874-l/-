from fastapi import FastAPI, UploadFile, File
import tempfile
from app.parser import parse_log
from app.utils import plot_level_counts, plot_error_trend

app = FastAPI(title="Log Analyzer API")

@app.post("/analyze")
async def analyze_log(file: UploadFile = File(...)):
    # 将上传的日志文件写入临时文件
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    # 解析日志
    df = parse_log(tmp_path)
    if df.empty:
        return {"message": "日志文件无有效数据"}

    # 统计结果
    level_counts = df["level"].value_counts().to_dict()
    level_chart = plot_level_counts(df)
    error_chart = plot_error_trend(df)

    return {
        "summary": {
            "total_logs": len(df),
            "levels": level_counts
        },
        "charts": {
            "level_distribution": f"data:image/png;base64,{level_chart}",
            "error_trend": f"data:image/png;base64,{error_chart}" if error_chart else None
        }
    }
