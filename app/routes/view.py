# Third party imports
import flask


routes = flask.Blueprint("view", __name__, url_prefix="/")


@routes.route("/", methods=("GET",))
def view():
    """
    Base page for user interaction
    """
    return flask.render_template("view.html")
