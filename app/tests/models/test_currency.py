# -*- coding: utf-8 -*-

# Third party imports
import pytest

# Application imports
import models


class TestCurrency:
    def test_invalid_input(self):
        # Setup
        inputs = (0.00, -1.91, "asdfas", "¯\\_(ツ)_/¯")

        # Calling & Testing
        for item in inputs:
            with pytest.raises(ValueError):
                models.currency.Currency.get(item)

    def test_not_found(self):
        # Calling & Testing
        with pytest.raises(ValueError):
            models.currency.Currency.get(-1)

    def test_get_all(self):
        # Calling
        results = models.currency.Currency.get_all()

        # Testing
        assert isinstance(results, list)
