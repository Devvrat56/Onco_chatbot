from flask import Flask
from flask_restx import Api
from flask_cors import CORS

from config import Config

api = Api(
    title="Oncology Assistant API",
    version="1.0",
    description="API for Oncology Support Chatbot",
    doc="/docs"
)

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={r"/api/*": {"origins": "*"}})  # change in production!

    api.init_app(app)

    # Register namespaces
    from .routes.chat import api as chat_ns
    api.add_namespace(chat_ns, path="/api/chat")

    return app