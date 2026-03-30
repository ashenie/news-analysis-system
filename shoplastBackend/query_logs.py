# query_logs.py

import time
import logging
from flask import request, has_request_context
from sqlalchemy import event
from sqlalchemy.engine import Engine

# 设置日志记录器
query_logger = logging.getLogger("sql_query_logger")
query_logger.setLevel(logging.INFO)

# 创建文件处理器，日志文件名为 query.log
file_handler = logging.FileHandler("query.log")
file_handler.setLevel(logging.INFO)

# 日志格式
formatter = logging.Formatter(
    '[%(asctime)s] %(levelname)s | %(message)s', datefmt='%Y-%m-%d %H:%M:%S'
)
file_handler.setFormatter(formatter)

# 添加处理器到 logger
query_logger.addHandler(file_handler)

def setup_query_logger():
    """启用 SQL 查询监听并记录到日志文件"""

    @event.listens_for(Engine, "before_cursor_execute")
    def before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
        conn.info.setdefault("query_start_time", []).append(time.time())

    @event.listens_for(Engine, "after_cursor_execute")
    def after_cursor_execute(conn, cursor, statement, parameters, context, executemany):
        total = time.time() - conn.info["query_start_time"].pop(-1)
        duration_ms = round(total * 1000, 2)

        # 获取请求上下文中的接口路径和 IP
        endpoint = request.endpoint if has_request_context() else 'system'
        ip_address = request.remote_addr if has_request_context() else 'system'

        # 拼接日志内容
        log_entry = f"{endpoint} | {ip_address} | {duration_ms} ms | {statement.strip()[:500]}"

        # 写入日志文件
        query_logger.info(log_entry)
