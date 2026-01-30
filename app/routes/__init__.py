from app.routes.webhook import webhook_bp
from app.routes.events import events_bp


def register_routes(app):
    app.register_blueprint(webhook_bp)
    app.register_blueprint(events_bp)
