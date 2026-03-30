from flask import Blueprint, request,jsonify,abort
from models import db, NewsClick
from sqlalchemy import func,cast,TIMESTAMP

lifecycle_bp = Blueprint('news', __name__, url_prefix='/api/news')


@lifecycle_bp.route('/<string:news_id>/lifecycle',methods=['GET'])
def news_lifecycle(news_id):
    granularity = request.args.get('granularity', 'day')  # 'day' 或 'month'

    if granularity == 'day':
        period_expr = func.to_char(cast(NewsClick.clicktime, TIMESTAMP), 'YYYY-MM-DD')
    elif granularity == 'month':
        period_expr = func.to_char(cast(NewsClick.clicktime, TIMESTAMP), 'YYYY-MM')
    else:
        return abort(400, description="granularity 参数仅支持 day 或 month")
    
    try:
        results = (
            db.session.query(period_expr.label('period'), func.count().label('clicks'),func.sum(NewsClick.dwelltime).label('dwelltime'))
            .filter(NewsClick.newsid == news_id)
            .group_by('period')
            .order_by('period')
            .all()
        )
    except Exception as e:
        return abort(500, description=f"查询错误：{str(e)}")

    return jsonify({
        'news_id': news_id,
        'granularity': granularity,
        'data': [{'period': row.period, 'clicks': row.clicks,'dwelltime': row.dwelltime} for row in results]
    })