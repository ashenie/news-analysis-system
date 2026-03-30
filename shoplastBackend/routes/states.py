from flask import Blueprint, request, jsonify, abort
from models import db
from sqlalchemy.sql import text

stats_bp = Blueprint('stats', __name__)

@stats_bp.route('/api/query/stats', methods=['GET'])
def combined_stat_query():
    # 参数解析
    granularity = request.args.get('granularity', 'day')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    topic = request.args.get('topic')
    user_id = request.args.get('user_id')
    user_ids = request.args.get('user_ids')  # 多个用户
    title_min = request.args.get('title_min', type=int)
    title_max = request.args.get('title_max', type=int)
    body_min = request.args.get('body_min', type=int)
    body_max = request.args.get('body_max', type=int)

    if granularity == 'day':
        period_expr = "TO_CHAR(c.\"clicktime\"::timestamptz, 'YYYY-MM-DD')"
    elif granularity == 'month':
        period_expr = "TO_CHAR(c.\"clicktime\"::timestamptz, 'YYYY-MM')"
    else:
        return abort(400, description="granularity 仅支持 day 或 month")

    # 构建 WHERE 条件
    where_clauses = []
    params = {}

    if start_date:
        where_clauses.append("c.\"clicktime\" >= :start_date")
        params["start_date"] = start_date
    if end_date:
        where_clauses.append("c.\"clicktime\" <= :end_date")
        params["end_date"] = end_date
    if topic:
        where_clauses.append("n.\"topic\" = :topic")
        params["topic"] = topic
    if user_id:
        where_clauses.append("c.\"userid\" = :user_id")
        params["user_id"] = user_id
    if user_ids:
        ids = user_ids.split(',')
        placeholders = ','.join([f":id{i}" for i in range(len(ids))])
        where_clauses.append(f'c."userid" IN ({placeholders})')
        for i, uid in enumerate(ids):
            params[f'id{i}'] = uid

    if title_min is not None:
        where_clauses.append("LENGTH(n.\"headline\") >= :title_min")
        params["title_min"] = title_min
    if title_max is not None:
        where_clauses.append("LENGTH(n.\"headline\") <= :title_max")
        params["title_max"] = title_max
    if body_min is not None:
        where_clauses.append("LENGTH(n.\"newsbody\") >= :body_min")
        params["body_min"] = body_min
    if body_max is not None:
        where_clauses.append("LENGTH(n.\"newsbody\") <= :body_max")
        params["body_max"] = body_max

    where_sql = " AND ".join(where_clauses)
    if where_sql:
        where_sql = "WHERE " + where_sql

    sql = f"""
        SELECT {period_expr} AS period, COUNT(*) AS count
        FROM news_click_log c
        JOIN news_info n ON c."newsid" = n."newsid"
        {where_sql}
        GROUP BY period
        ORDER BY period
    """

    try:
        result = db.session.execute(text(sql), params)
        rows = result.fetchall()
    except Exception as e:
        return abort(500, description=f"数据库查询出错: {str(e)}")

    data = [{"period": row.period, "count": row.count} for row in rows]

    return jsonify({
        "granularity": granularity,
        "data": data
    })
