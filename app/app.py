# Third party imports
import flask

# Application imports
import routes
import config
import models


# Build & Configure Application
app = flask.Flask(config.CONF["app"]["name"])
app.config.update(
    **{key.upper(): value for key, value in config.CONF["app"].items()}
)
app.register_blueprint(routes.currency.routes)
app.register_blueprint(routes.exchange.routes)
app.register_blueprint(routes.view.routes)

# Launch DB connection
models.database.init_db(models.database.BASE, models.database.ENGINE)
