import os
import logging
from flask import Flask
from .config import Config

def create_app(config_class=Config):
    # Initialize Flask app with correct template and static folders
    # Since proper project structure has templates/static at root, we point to them
    app = Flask(__name__, 
                template_folder='../templates',
                static_folder='../static')
    
    app.config.from_object(config_class)
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Ensure upload folder exists
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    
    # Register routes
    from .routes import main as main_blueprint
    app.register_blueprint(main_blueprint)
    
    return app
