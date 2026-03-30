from flask import Blueprint, jsonify
from models import db
from sqlalchemy.sql import text

hotspot_bp = Blueprint('hotspot', __name__)

@hotspot_bp.route('/api/news/hotspot/features', methods=['GET'])
def analyze_hot_news_features():
    sql = """
        WITH total_clicks AS (
        SELECT 
            n.newsid,
            n.category,
            n.topic,
            LENGTH(n.headline) AS title_length,
            LENGTH(n.newsbody) AS body_length,
            COUNT(*) AS click_count
        FROM news_click_log c
        JOIN news_info n ON c.newsid = n.newsid
        GROUP BY n.newsid, n.category, n.topic, n.headline, n.newsbody
    ),
    threshold AS (
        SELECT percentile_cont(0.9) WITHIN GROUP (ORDER BY click_count) AS cutoff FROM total_clicks
    )
    SELECT 
        t.category, 
        t.topic,
        ROUND(AVG(t.title_length)) AS avg_title_len,
        ROUND(AVG(t.body_length)) AS avg_body_len,
        COUNT(*) AS hot_news_count
    FROM total_clicks t, threshold th
    WHERE t.click_count >= th.cutoff
    GROUP BY t.category, t.topic
    ORDER BY hot_news_count DESC
    LIMIT 10
    """
    result = db.session.execute(text(sql)).fetchall()

    data = [
        {
            "category": row.category,
            "topic": row.topic,
            "avg_title_length": row.avg_title_len,
            "avg_body_length": row.avg_body_len,
            "hot_news_count": row.hot_news_count
        }
        for row in result
    ]

    return jsonify({"hot_news_features": data})
