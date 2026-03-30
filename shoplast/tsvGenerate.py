# import pandas as pd
# from datetime import datetime, timedelta

# def parse_train_tsv(input_path, output_path):
#     df = pd.read_csv(input_path, sep='\t')

#     output_rows = []
    
#     for idx, row in df.iterrows():
#         user_id = row['UserID']
#         click_ids = row['ClicknewsID'].split()
#         dwell_times = list(map(int, row['dwelltime'].split()))
#         start_times = row['exposure_time'].split('#TAB#')
        

#         min_len = min(len(click_ids), len(dwell_times), len(start_times))

#         if len(click_ids) != len(start_times):
#             print(f"[警告] 第 {idx+1} 行数据不一致：ClicknewsID={len(click_ids)}, start={len(start_times)}")

#         for i in range(min_len):
#             news_id = click_ids[i]
#             dwell_time = dwell_times[i]
#             try:
#                 click_time = datetime.strptime(start_times[i], '%m/%d/%Y %I:%M:%S %p')
#                 feedback = "none"
#                 output_rows.append([
#                     user_id, news_id,
#                     click_time.strftime('%Y-%m-%d %H:%M:%S'),
#                     dwell_time, feedback
#                 ])
#             except Exception as e:
#                 print(f"[错误] 解析第 {idx+1} 行第 {i+1} 个 start 时间失败：{e}")
#         if pd.notna(row.get('pos')) and pd.notna(row.get('start')) and pd.notna(row.get('end')):
#             try:
#                 pos_ids = row['pos'].split()
#                 dwelltime_pos_list = list(map(int, row['dwelltime_pos'].split())) if pd.notna(row['dwelltime_pos']) else [60] * len(pos_ids)
#                 start_time = datetime.strptime(row['start'], '%m/%d/%Y %I:%M:%S %p')
#                 end_time = datetime.strptime(row['end'], '%m/%d/%Y %I:%M:%S %p')
#                 interval = (end_time - start_time) / max(1, len(pos_ids))

#                 for i, news_id in enumerate(pos_ids):
#                     click_time = start_time + i * interval
#                     dwell_time = dwelltime_pos_list[i] if i < len(dwelltime_pos_list) else 60
#                     output_rows.append([user_id, news_id, click_time.strftime('%Y-%m-%d %H:%M:%S'), dwell_time, 'pos'])
#             except Exception as e:
#                 print(f"[错误] 第 {idx+1} 行点赞数据解析失败：{e}")

#         # 处理 neg 点踩数据
#         if pd.notna(row.get('neg')) and pd.notna(row.get('end')):
#             try:
#                 neg_ids = row['neg'].split()
#                 neg_start_time = datetime.strptime(row['end'], '%m/%d/%Y %I:%M:%S %p') + timedelta(seconds=1)
#                 for i, news_id in enumerate(neg_ids):
#                     click_time = neg_start_time + timedelta(seconds=i * 10)
#                     output_rows.append([user_id, news_id, click_time.strftime('%Y-%m-%d %H:%M:%S'), 0, 'neg'])
#             except Exception as e:
#                 print(f"[错误] 第 {idx+1} 行点踩数据解析失败：{e}")
    
#     out_df = pd.DataFrame(output_rows, columns=['UserID', 'NewsID', 'ClickTime', 'DwellTime', 'Feedback'])
#     out_df.to_csv(output_path, sep='\t', index=False)

# input_path="./dataset/PENS/train.tsv"
# output_path="./dataset/PENS/clickLog.tsv"
# parse_train_tsv(input_path,output_path)

import pandas as pd

df = pd.read_csv('./dataset/PENS/clickLog_dedup_bsorted.tsv', sep='\t', low_memory=False)
print("实际读取到的列名：", df.columns.tolist())
