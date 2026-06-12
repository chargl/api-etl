from flask import Flask
from flask_migrate import Migrate

from config import DATABASE_SERVER, DATABASE_PORT, DATABASE_DB, DATABASE_USER, DATABASE_PASSWORD, DB
from controllers import health_bp, contact_bp, stats_bp, imports_bp

import models


def create_app():
    app = Flask(__name__)

    # Register blueprints
    app.register_blueprint(health_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(stats_bp)
    app.register_blueprint(imports_bp)

    # Config SQLalchemy
    migrate = Migrate()
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"postgresql://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_SERVER}:{DATABASE_PORT}/{DATABASE_DB}"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    DB.init_app(app)
    migrate.init_app(app, DB)

    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
