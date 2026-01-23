import yaml
from apiflask import APIFlask
from dotenv import load_dotenv

load_dotenv()


def create_app(test_config=None):
    # create and configure the app
    app = APIFlask(__name__, instance_relative_config=False)
    app.config.from_mapping(SECRET_KEY="dev", OPENAPI_YAML_PATH="/openapi.yaml")

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile("config.py", silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)
    from .api_billing import Billing
    from .api_movie import Movies

    app.register_blueprint(Movies)
    app.register_blueprint(Billing)

    with app.app_context():
        with open("static/openapi.yaml", "w") as f:
            # app.spec is the auto-generated OpenAPI dictionary
            yaml.dump(app.spec, f, default_flow_style=False)

    return app
