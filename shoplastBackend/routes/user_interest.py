from flask import Blueprint, request, jsonify, abort
from models import db
from sqlalchemy.sql import text

user_interest_bp = Blueprint('user_interest', __name__)

@user_interest_bp.route('/api/user/interest', methods=['GET'])
def get_user_interest_trend():
    user_id = request.args.get('user_id')
    granularity = request.args.get('granularity', 'day')

    if not user_id:
        return abort(400, description="必须提供 user_id 参数")

    if granularity == 'day':
        time_expr = "TO_CHAR(c.\"clicktime\"::timestamptz, 'YYYY-MM-DD')"
    elif granularity == 'month':
        time_expr = "TO_CHAR(c.\"clicktime\"::timestamptz, 'YYYY-MM')"
    else:
        return abort(400, description="granularity 参数仅支持 day 或 month")

    # PostgreSQL 使用 DISTINCT ON 提取每个 period 中点击最多的类别
    sql = f"""
        SELECT DISTINCT ON (period) period, category, count
        FROM (
            SELECT 
                {time_expr} AS period,
                n."category" AS category,
                COUNT(*) AS count
            FROM news_click_log c
            JOIN news_info n ON c."newsid" = n."newsid"
            WHERE c."userid" = :user_id
            GROUP BY period, category
            ORDER BY period, count DESC
        ) sub
        ORDER BY period, count DESC
    """

    try:
        result = db.session.execute(text(sql), {"user_id": user_id})
        rows = result.fetchall()
    except Exception as e:
        return abort(500, description=f"数据库查询出错: {str(e)}")

    data = [{"period": row.period, "category": row.category, "count": row.count} for row in rows]

    return jsonify({
        "user_id": user_id,
        "granularity": granularity,
        "data": data
    })
