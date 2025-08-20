from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from Healthinsurance.Config import DevelopmentConfig
from Healthinsurance.extention import db
import sys
def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)

    app.config.from_object(config_class)
    """Construct the core application."""
    db.init_app(app)
    with app.app_context():
        # Imports
        from Healthinsurance.models import SignUp
        from Healthinsurance.route.UserRoutes import user_bp
        app.register_blueprint(user_bp)
        # Initialize Global db
        db.create_all()

    return app
