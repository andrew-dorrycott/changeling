# -*- coding: utf-8 -*-

# Standard imports
import json
import unittest.mock

# Third party imports
import pytest

# Application imports
import routes


@unittest.mock.patch(
    "routes.exchange.flask", name="flask", new_mock=unittest.mock.MagicMock()
)
class TestExchange:
    def test_invalid_input(self, flask):
        # Setup
        flask.request.get_json.return_value = {
            "amount": "sdfasd",
            "currency": 1,
        }

        # Calling & Testing
        with pytest.raises(ValueError):
            routes.exchange.exchange()

    def test_valid_input(self, flask):
        # Setup
        flask.request.get_json.return_value = {"amount": 1.91, "currency": 1}

        # Calling
        results = json.loads(routes.exchange.exchange())

        # Testing
        assert isinstance(results, dict)
