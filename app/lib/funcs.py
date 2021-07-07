# Standard imports
import cgi
import collections
import functools
import json
import logging

# Application imports
from . import exc
import models


LOGGER = logging.getLogger(__name__)


def calculate_change(amount=0.00, currency=None):
    """
    Takes in any amount and converts it to its change equivalent

    :param amount: Amount of money to convert to change
    :type amount: float or int
    :param currency: Selected Currency
    :type currency: app.models.currency.CurrencyItem
    :returns: Minimum coin required to create change
    :rtype: collections.OrderedDict
    """
    results = collections.OrderedDict()

    if currency is None:
        return results

    # Cannot make change of negative (debt) unless the bank makes a loan
    if amount < 0:
        amount = 0

    for coin_value, coin_name in currency.coins.items():
        results[coin_name] = int(amount / coin_value)
        # Because floating point percision loves to float, Stay on target!
        amount = round(amount % coin_value, 2)

    return results


def handle_api():
    """
    Provides a default response handler for all API functions; cuts down on
    repeat code and custom error handling

    :returns: The decorated function
    :rtype: function
    """

    def wrapper(function):
        """
        The outer wrapper for :func:`handle_api`

        :param function: The function to handle output from
        :type function: function
        :returns: The wrapped function
        :rtype: function
        """

        @functools.wraps(function)
        def wrapped(*args, **kwargs):
            """
            Handles outputs & errors from calling the provided function

            :param args: Argument list passed to `function`
            :type args: list
            :param kwargs: Arugment dict passed to `function`
            :type kwargs: dict
            :returns: list of json data, status code, and response headers
            :rtype: list(json, int, dict)
            """
            try:
                result = function(*args, **kwargs)
                headers = {"Content-Type": "application/json"}

                if isinstance(result, tuple) is False:
                    status_code = 200
                elif len(result) == 1:
                    result = result[0]
                elif len(result) == 2:
                    result = result[0]
                    status_code = result[1]
                elif len(result) == 3:
                    result = result[0]
                    status_code = result[1]
                    headers = result[2]
                else:
                    raise NotImplementedError(
                        "'{}' returned 4+ items to unpack, got: '{}'".format(
                            function, result
                        )
                    )

                models.database.SESSION.commit()
                return json.dumps(result), status_code, headers
            except Exception as error:
                models.database.SESSION.rollback()
                if isinstance(error, exc.APIException) is False:
                    # Unknown error, log it to be handled
                    LOGGER.exception(error)

                status_code = getattr(error, "status_code", 500)
                data = json.dumps({"error": cgi.html.escape(str(error))})
                headers = {"Content-Type": "application/json"}

                return data, status_code, headers

        return wrapped

    return wrapper
