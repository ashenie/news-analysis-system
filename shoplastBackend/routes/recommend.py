from flask import Blueprint, request, jsonify, abort
from models import db
from sqlalchemy.sql import text

recommend_bp = Blueprint('recommend', __name__)

@recommend_bp.route('/api/recommend', methods=['GET'])
def recommend_news():
    user_id = request.args.get('user_id')
    limit = int(request.args.get('limit', 10))

    if not user_id:
        return abort(400, description="请提供 user_id 参数")

    # 1. 获取用户最近浏览过的新闻的主题/类别
    recent_sql = """
        SELECT DISTINCT category, topic
    FROM (
        SELECT n."category", n."topic", c."clicktime"
        FROM news_click_log c
        JOIN news_info n ON c."newsid" = n."newsid"
        WHERE c."userid" = :user_id
        ORDER BY c."clicktime" DESC
        LIMIT 50
    ) AS sub
    """
    result = db.session.execute(text(recent_sql), {"user_id": user_id})
    recent_rows = result.fetchall()

    if not recent_rows:
        return jsonify({"user_id": user_id, "recommendations": []})

    # 2. 获取相同类别/主题的其他新闻，按点击量排序
    categories = [row.category for row in recent_rows]
    topics = [row.topic for row in recent_rows]

    recommend_sql = """
        SELECT n."newsid", n."headline", n."category", n."topic"
        FROM news_info n
        LEFT JOIN (
            SELECT "newsid", COUNT(*) as click_count
            FROM news_click_log
            GROUP BY "newsid"
        ) as clicks ON n."newsid" = clicks."newsid"
        WHERE (n."category" = ANY(:categories) OR n."topic" = ANY(:topics))
          AND n."newsid" NOT IN (
              SELECT "newsid" FROM news_click_log WHERE "userid" = :user_id
          )
        ORDER BY click_count DESC NULLS LAST
        LIMIT :limit
    """
    rec_result = db.session.execute(
        text(recommend_sql),
        {
            "categories": categories,
            "topics": topics,
            "user_id": user_id,
            "limit": limit
        }
    )
    rec_rows = rec_result.fetchall()

    data = [
        {
            "NewsId": row.newsid,
            "Headline": row.headline,
            "Category": row.category,
            "Topic": row.topic
        }
        for row in rec_rows
    ]

    return jsonify({"user_id": user_id, "recommendations": data})
