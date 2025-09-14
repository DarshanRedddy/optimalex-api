from flask import Flask
from .views import api_bp
from .error_handlers import register_error_handlers

def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(api_bp, url_prefix="/api")
    register_error_handlers(app)
    return app
