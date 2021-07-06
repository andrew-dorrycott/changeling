# -*- coding: utf-8 -*-

# Standard imports
import json

# Application imports
import routes


class TestCurrency:
    def test_view_all(self):
        # Calling
        results, status_code, headers = routes.currency.view_all()
        results = json.loads(results)

        # Testing
        assert status_code == 200
        assert isinstance(results, list)
        assert isinstance(headers, dict)

    def test_view_one(self):
        # Calling
        results, status_code, headers = routes.currency.view_one(currency_id=1)
        results = json.loads(results)

        # Testing
        assert status_code == 200
        assert isinstance(results, dict)
        assert isinstance(headers, dict)
