# Standard imports
import collections

# Third party imports
import sqlalchemy

# Application imports
from . import database
import lib


class Currency(database.BASE):
    __tablename__ = "currencies"

    # Due to the complexities of Composite Foreign keys in SQLAlchemy a
    # traditional single id primary_key column will be used
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True)
    name = sqlalchemy.Column(sqlalchemy.String)
    coins = sqlalchemy.Column(sqlalchemy.JSON)

    @classmethod
    def get(cls, currency_id):
        """
        Returns a given selected currency's data, otherwise raises an error

        :returns: Currency data
        :rtype: dict
        :raises ValueError: When provided currency_id not found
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
