# -*- coding: utf-8 -*-

# Third party imports
import pytest

# Application imports
import models


class TestCurrency:
    def test_bad_input(self):
        """
        Invalid inputs
        """
        # Setup
        inputs = (0.00, -1.91, "asdfas", "¯\\_(ツ)_/¯")

        # Calling & Testing
        for item in inputs:
            with pytest.raises(ValueError):
                models.currency.Currency.get(item)

    def test_not_found(self):
        """
        Item not found
        """
        # Calling & Testing
        with pytest.raises(ValueError):
            models.currency.Currency.get(-1)

    def test_get_all(self):
        """
        Item not found
        """
        # Calling
        results = models.currency.Currency.get_all()

        # Testing
        assert isinstance(results, list)
