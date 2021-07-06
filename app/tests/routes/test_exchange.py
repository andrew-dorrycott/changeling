# -*- coding: utf-8 -*-

# Standard imports
import json
import unittest.mock

# Application imports
import routes


@unittest.mock.patch(
    "routes.exchange.flask", name="flask", new_mock=unittest.mock.MagicMock()
)
class TestExchange:
    def test_invalid_input(self, flask):
        # Setup
        flask.request.get_json.return_value = {"amount": "~Z", "currency": 1}

        # Calling
        results, status_code, headers = routes.exchange.exchange()
        results = json.loads(results)

        # Testing
        assert isinstance(results, dict)
        assert "error" in results
        assert status_code == 400
        assert isinstance(headers, dict)

    def test_valid_input(self, flask):
        # Setup
        flask.request.get_json.return_value = {"amount": 1.91, "currency": 1}

        # Calling
        results, status_code, headers = routes.exchange.exchange()
        results = json.loads(results)

        # Testing
        assert status_code == 200
        assert isinstance(results, dict)
        assert isinstance(headers, dict)
