from flask import Flask
from app.api.orders import orders_bp
from app.api.integrations import integrations_bp

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"
    app.register_blueprint(orders_bp, url_prefix="/api/orders")
    app.register_blueprint(integrations_bp, url_prefix="/api/integrations")
    return app
