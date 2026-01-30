from flask import Flask
from app.extensions import mongo
from app.routes import register_routes


def create_app():
    app = Flask(__name__, 
                template_folder='../templates',
                static_folder='../static')
    
    # Initialize extensions
    mongo.init_app(app)
    
    # Register routes
    register_routes(app)
    
    return app
