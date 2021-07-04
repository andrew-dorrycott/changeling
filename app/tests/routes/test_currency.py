# -*- coding: utf-8 -*-

# Standard imports
import json

# Application imports
import routes


class TestCurrency:
    def test_view_all(self):
        # Calling
        results = json.loads(routes.currency.view_all())

        # Testing
        assert isinstance(results, list)

    def test_view_one(self):
        # Calling
        results = json.loads(routes.currency.view_one(currency_id=1))

        # Testing
        assert isinstance(results, dict)
