import pandas as pd
from sqlalchemy import create_engine
import numpy as np

# 数据库连接信息
db_url = 'postgresql+psycopg2://postgres:1234@localhost:5432/news_analysis'
engine = create_engine(db_url)

# 读取 TSV 文件，只保留需要的列
tsv_path = './dataset/PENS/news.tsv'

# 尝试读取文件
try:
    df = pd.read_csv(tsv_path, sep='\t', encoding='utf-8', dtype=str, usecols=[
        'NewsID', 'Category', 'Topic', 'Headline', 'News body'
    ])
except Exception as e:
    print(f"读取文件失败: {e}")
    exit()

# 替换缺失值为空（None）
df = df.replace({np.nan: None})

# 重命名列以匹配数据库字段
df.rename(columns={
    'NewsID': 'newsid',
    'Category': 'category',
    'Topic': 'topic',
    'Headline': 'headline',
    'News body': 'newsbody'
}, inplace=True)

# 写入数据库，分批插入以避免内存或格式错误导致中断
batch_size = 1000
for i in range(0, len(df), batch_size):
    batch_df = df.iloc[i:i + batch_size]
    try:
        batch_df.to_sql('news_info', engine, if_exists='append', index=False)
        print(f"已成功导入第 {i} 到 {i + batch_size} 行")
    except Exception as e:
        print(f"导入第 {i} 行时出错: {e}")
