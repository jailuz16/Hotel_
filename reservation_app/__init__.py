from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os

db = SQLAlchemy()
login = LoginManager()

def build_app():
    app = Flask(__name__)
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(root, 'oasis_reservas.db')
    app.config['SECRET_KEY'] = 'oasis-secret-123'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login.init_app(app)

    with app.app_context():
        from . import models, endpoints, users
        db.create_all()
        app.register_blueprint(endpoints.api_bp)
        app.register_blueprint(users.user_bp)
    return app
