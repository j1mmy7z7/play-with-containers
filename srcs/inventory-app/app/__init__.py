import os

from dotenv import load_dotenv
from flask import Flask
from sqlalchemy.engine import URL

from .database import db

load_dotenv()


def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=False)

    # db_key = os.getenv("INVENTORY_DATABASE_URL")
    db_user = os.getenv("INVENTORY_DATABASE_USER")
    db_name = os.getenv("INVENTORY_DATABASE")
    db_pass = os.getenv("INVENTORY_DATABASE_PASS")
    db_host = os.getenv("INVENTORY_DATABASE_HOST")
    # db_port = os.getenv("DATABASE_PORT")

    url = URL.create(
        drivername="postgresql",
        username=db_user,
        host=db_host,
        database=db_name,
        password=db_pass,
        port=5432,
    )

    app.config.from_mapping(
        SECRET_KEY="dev",
        SQLALCHEMY_DATABASE_URI=url,
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    db.init_app(app)

    from .routes import bp

    app.register_blueprint(bp)

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile("config.py", silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    with app.app_context():
        from .models import Movie

        db.create_all()

    return app
