# Standard imports
import collections

# Third party imports
import sqlalchemy

# Application imports
from . import database
import lib


class Currency(database.BASE):
    """
    Design to be quickly swapped out for DB integration without changing any of
    the code calling this class
    """
    __tablename__ = "currencies"

    # Due to the complexities of Composite Foreign keys in SQLAlchemy a
    # traditional single id primary_key column will be used
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True)
    name = sqlalchemy.Column(sqlalchemy.String)
    coins = sqlalchemy.Column(sqlalchemy.JSON)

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

        currency = (
            database.SESSION.query(cls).filter(cls.id == currency_id).first()
        )

        # Nothing found, report the error
        if currency is None:
            raise lib.exc.NotFound(
                "No currency with id: {}".format(currency_id)
            )

        return {
            "id": currency.id,
            "name": currency.name,
            "coins": collections.OrderedDict(
                (float(key), value)
                for key, value in currency.coins.items()
            ),
        }

    @classmethod
    def get_all(cls):
        """
        Returns all available currencies and their data

        :returns: A list of all currencies
        :rtype: list(dict)
        """
        results = []
        for currency in database.SESSION.query(cls).all():
            results.append(
                {
                    "id": currency.id,
                    "name": currency.name,
                    "coins": collections.OrderedDict(
                        (float(key), value)
                        for key, value in currency.coins.items()
                    ),
                }
            )

        return results
