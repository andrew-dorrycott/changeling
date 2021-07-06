# Third party imports
import flask

# Application imports
import lib
import models


routes = flask.Blueprint("exchange", __name__, url_prefix="/v1/exchange")


@routes.route("/", methods=("POST",))
@lib.funcs.handle_api()
def exchange():
    """
    API endpoint for performing exchanges with a selected currency for a
    given amount

    :returns: Amount of coin to equal the currency
    :rtype: json
    """
    body = flask.request.get_json()
    amount = body.get("amount")
    currency_id = body.get("currency")

    try:
        amount = float(amount)
    except Exception:
        raise lib.exc.InvalidInput(
            "Invalid input for amount: '{}'".format(amount)
        )

    currency = models.currency.Currency.get(currency_id)

    return lib.funcs.calculate_change(amount, currency)
