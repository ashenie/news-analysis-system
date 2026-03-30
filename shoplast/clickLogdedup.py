import pandas as pd

def fast_deduplicate(input_path, output_path):
    df = pd.read_csv(input_path, sep='\t')

    # 将反馈为非 none 的排在前面
    df['FeedbackPriority'] = df['Feedback'].apply(lambda x: 0 if x != 'none' else 1)

    # 按优先级排序，优先保留 pos/neg 的记录
    df.sort_values(by=['UserID', 'NewsID', 'ClickTime', 'FeedbackPriority'], inplace=True)

    # drop_duplicates 保留每组第一个（优先级最高的那条）
    dedup_df = df.drop_duplicates(subset=['UserID', 'NewsID', 'ClickTime'], keep='first').copy()

    # 删除辅助列
    dedup_df.drop(columns=['FeedbackPriority'], inplace=True)

    dedup_df.to_csv(output_path, sep='\t', index=False)

# 调用
input_path = "./dataset/PENS/clickLog.tsv"
output_path = "./dataset/PENS/clickLog_dedup.tsv"
fast_deduplicate(input_path, output_path)

