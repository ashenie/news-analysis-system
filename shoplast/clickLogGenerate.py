import pandas as pd
import time
from datetime import datetime

def simulate_click_log_stream(input_path, log_path, log_format="text", interval=0.1):
    col_names = ['UserId', 'NewsId', 'ClickTime', 'DwellTime', 'Feedback']
    
    # 注意设置 header=None，防止把第一行当作列名
    df = pd.read_csv(input_path, sep='\t', header=None, names=col_names, low_memory=False)
    
    with open(log_path, 'a', encoding='utf-8') as f:
        for _, row in df.iterrows():
            timestamp = pd.to_datetime(row['ClickTime']).strftime('%Y-%m-%d %H:%M:%S')

            if log_format == "text":
                log_line = f"[{timestamp}] UserID={row['UserId']} NewsID={row['NewsId']} ClickTime={row['ClickTime']} DwellTime={row['DwellTime']} Feedback={row['Feedback']}"
            elif log_format == "json":
                log_line = (
                    '{'
                    f'"UserID": "{row["UserId"]}", '
                    f'"NewsID": "{row["NewsId"]}", '
                    f'"ClickTime": "{row["ClickTime"]}", '
                    f'"DwellTime": {row["DwellTime"]}, '
                    f'"Feedback": "{row["Feedback"]}"'
                    '}'
                )
            else:
                raise ValueError("log_format must be 'text' or 'json'")

            f.write(log_line + '\n')
            f.flush()  # 强制刷新，Flume 能立即读取到
            time.sleep(interval)

# 使用方式
input_path = "./dataset/PENS/clickLog_dedup_sorted.tsv"
log_path = "D:/kafka/logs/simulated_click.log"  # Flume 将 tail 这个文件
simulate_click_log_stream(input_path, log_path, log_format="text", interval=0.1)


