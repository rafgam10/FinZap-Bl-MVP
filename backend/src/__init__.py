from flask import Flask
from .settings.config import Config
from .settings.extensions import db, migrate, jwt, cors

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)

    try:
        from .routes import register_routes
        register_routes(app)
        
        # Import Models
        from src.models.usuario_model import Usuario
        
        
    except Exception:
        pass

    return app
