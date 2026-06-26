from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app)
    
    # Configuration
    from app.config import Config
    app.config.from_object(Config)
    
    return app
