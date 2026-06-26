#!/usr/bin/env python
"""
Application entry point
"""
import os
from app import create_app

if __name__ == '__main__':
    app = create_app()
    
    # Load configuration
    config_name = os.environ.get('FLASK_ENV', 'development')
    if config_name == 'production':
        from app.config import ProductionConfig
        app.config.from_object(ProductionConfig)
    elif config_name == 'testing':
        from app.config import TestingConfig
        app.config.from_object(TestingConfig)
    else:
        from app.config import DevelopmentConfig
        app.config.from_object(DevelopmentConfig)
    
    app.run(
        host=os.environ.get('FLASK_HOST', '0.0.0.0'),
        port=int(os.environ.get('FLASK_PORT', 5000)),
        debug=app.config['DEBUG']
    )
