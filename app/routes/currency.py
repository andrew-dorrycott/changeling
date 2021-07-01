# Standard imports
import json

# Third party imports
import flask

# Application imports
import app


routes = flask.Blueprint("currency", __name__, url_prefix="/v1/currency")


class Currencies(object):
    @routes.route("/", methods=("GET",))
    def view_all(self):
        """
        API endpoint for seeing all avaiable currencies

        :returns: Available currencies and what their coin value/name is
        :rtype: json
        """
        return json.dumps(list(self.currencies.values()))

    @routes.route("/<currency_id>", methods=("GET",))
    def view_one(self, currency_id):
        """
        API endpoint for viewing a specific currency

        :returns: Specific currency's coin value/name data
        :rtype: json
        """
        return json.dumps(app.models.currency.Currency.get(currency_id))
