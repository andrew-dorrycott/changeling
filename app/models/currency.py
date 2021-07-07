# Standard imports
import collections

# Application imports
import lib


class CurrencyItem(object):
    """
    Fills in the place for a DB record
    """
    def __init__(self, id, name, coins):
        self.id = id
        self.name = name
        self.coins = coins

    def to_dict(self):
        """
        Convert the object to a dict for API output

        :returns: Json-able dict
        :rtype: dict
        """
        return {
            "id": self.id,
            "name": self.name,
            "coins": self.coins
        }


class Currency(object):
    """
    Design to be quickly swapped out for DB integration without changing any of
    the code calling this class
    """

    currencies = {
        1: CurrencyItem(
            id=1,
            name="US Dollar",
            coins=collections.OrderedDict(
                (
                    (1.00, "Silver-dollar"),
                    (0.50, "Half-dollar"),
                    (0.25, "Quarter"),
                    (0.10, "Dime"),
                    (0.05, "Nickel"),
                    (0.01, "Penny"),
                )
            ),
        ),
        2: CurrencyItem(
            id=2,
            name="Pound Sterling",
            coins=collections.OrderedDict(
                (
                    (2.00, "Two Pounds"),
                    (1.00, "One Pound"),
                    (0.50, "Fifty Pence"),
                    (0.25, "Twenty-five Pence"),
                    (0.20, "Twenty Pence"),
                    (0.10, "Ten Pence"),
                    (0.05, "Five Pence"),
                    (0.02, "Two Pence"),
                    (0.01, "One Pence"),
                )
            ),
        ),
        3: CurrencyItem(
            id=3,
            # I give it a solid
            name="5 outta 7",
            coins=collections.OrderedDict(
                (
                    (4.48, "7 outta 7"),
                    (2.24, "6 outta 7"),
                    (1.12, "5 outta 7"),
                    (0.56, "4 outta 7"),
                    (0.28, "3 outta 7"),
                    (0.14, "2 outta 7"),
                    (0.07, "1 outta 7"),
                    (0.01, "0 outta 7"),
                )
            ),
        ),
    }

    @classmethod
    def get(cls, currency_id):
        """
        Returns a given selected currency's data, otherwise raises an error

        :returns: Currency data
        :rtype: dict
        :raises lib.exc.NotFound: When currency_id is not found
        :raises lib.exc.InvalidInput: When currency_id is not an int
        """
        try:
            currency_id = int(currency_id)
        except Exception:
            raise lib.exc.InvalidInput(
                "Invalid currency id: '{}'".format(currency_id)
            )

        data = cls.currencies.get(currency_id)

        # Nothing found, report the error
        if data is None:
            raise lib.exc.NotFound(
                "No currency with id: {}".format(currency_id)
            )

        return data

    @classmethod
    def get_all(cls):
        """
        Returns all available currencies and their data

        :returns: A list of all currencies
        :rtype: list(dict)
        """
        return list(cls.currencies.values())
