# Standard imports
import cgi
import json

# Third party imports
import flask

# Application imports
import lib
import routes


routes = flask.Blueprint("exchange", __name__, url_prefix="/v1/exchange")


class Exchange(object):
    @routes.route("/", methods=("POST",))
    def exchange(self):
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
            raise ValueError(
                "Invalid input for amount: '{}'".format(
                    cgi.html.escape(amount)
                )
            )

        currency = routes.currencies.Currencies.get(currency_id)

        return json.dumps(lib.funcs.calculate_change(amount, currency))
