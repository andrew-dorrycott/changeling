# Standard imports
import json

# Third party imports
import flask

# Application imports
import models


routes = flask.Blueprint("currency", __name__, url_prefix="/v1/currency")


@routes.route("/", methods=("GET",))
def view_all():
    """
    API endpoint for seeing all avaiable currencies

    :returns: Available currencies and what their coin value/name is
    :rtype: json
    """
    return json.dumps(models.currency.Currency.get_all())


@routes.route("/<currency_id>", methods=("GET",))
def view_one(currency_id):
    """
    API endpoint for viewing a specific currency

    :returns: Specific currency's coin value/name data
    :rtype: json
    """
    return json.dumps(models.currency.Currency.get(currency_id))
