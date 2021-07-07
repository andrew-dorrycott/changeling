# Third party imports
import flask

# Application imports
import lib
import models


routes = flask.Blueprint("currency", __name__, url_prefix="/v1/currency")


@routes.route("/", methods=("GET",))
@lib.funcs.handle_api()
def view_all():
    """
    API endpoint for seeing all avaiable currencies

    :returns: Available currencies and what their coin value/name is
    :rtype: json
    """
    return [
        currency.to_dict() for currency in models.currency.Currency.get_all()
    ]


@routes.route("/<currency_id>", methods=("GET",))
@lib.funcs.handle_api()
def view_one(currency_id):
    """
    API endpoint for viewing a specific currency

    :returns: Specific currency's coin value/name data
    :rtype: json
    """
    return models.currency.Currency.get(currency_id=currency_id).to_dict()
