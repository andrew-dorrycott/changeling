# Third party imports
import flask

# Application imports
import routes
import config


app = flask.Flask(config.CONF["app"]["name"])
app.register_blueprint(routes.currency.routes)
app.register_blueprint(routes.exchange.routes)
app.register_blueprint(routes.view.routes)
