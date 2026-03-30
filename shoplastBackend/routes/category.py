from flask import Blueprint, request, jsonify, abort
from models import db
from sqlalchemy.sql import text

category_bp = Blueprint('single_category', __name__)

@category_bp.route('/api/category/trend', methods=['GET'])
def get_single_category_trend():
    category = request.args.get('category')
    granularity = request.args.get('granularity', 'day')

    if not category:
        return abort(400, description="必须提供 category 参数")

    if granularity == 'day':
        time_format = "TO_CHAR(c.\"clicktime\"::timestamptz, 'YYYY-MM-DD')"
    elif granularity == 'month':
        time_format = "TO_CHAR(c.\"clicktime\"::timestamptz, 'YYYY-MM')"
    else:
        return abort(400, description="granularity 参数只能是 day 或 month")

    sql = f"""
        SELECT {time_format} AS period, COUNT(*) AS count
        FROM news_click_log c
        JOIN news_info n ON c."newsid" = n."newsid"
        WHERE n."category" = :category
        GROUP BY period
        ORDER BY period
    """

    try:
        result = db.session.execute(text(sql), {"category": category})
        rows = result.fetchall()
    except Exception as e:
        return abort(500, description=f"数据库查询出错: {str(e)}")

    data = [{"period": row.period, "count": row.count} for row in rows]

    return jsonify({
        "category": category,
        "granularity": granularity,
        "data": data
    })
