from .newsLifeCycle import lifecycle_bp
from .category import category_bp
from .hot_spot import hotspot_bp
from .recommend import recommend_bp
from .states import stats_bp
from .user_interest import user_interest_bp


def register_routes(app):
    app.register_blueprint(lifecycle_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(hotspot_bp)
    app.register_blueprint(recommend_bp)
    app.register_blueprint(stats_bp)
    app.register_blueprint(user_interest_bp)
