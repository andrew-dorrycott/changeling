# Third party imports
import flask

# Application imports
import routes
import config


app = flask.Flask(
    config.config["app"]["name"], instance_relative_config=True
)
app.config.from_mapping(config.config)
app.register_blueprint(routes.currency.routes)
app.register_blueprint(routes.exchange.routes)
