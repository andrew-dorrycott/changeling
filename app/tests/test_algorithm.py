# -*- coding: utf-8 -*-

# Application imports
import app


class TestAlgorithm:
    def setup(self):
        self.base_currency = app.lib.models.currency.Currency.get(1)

    def exactly_1_of_everything(self):
        """
        This test is critical to ensure we don't run into the Python precision
        issue. Without it, the penny is lost and only 1.90 is returned
        """
        # Setup
        expected = {1.0: 1, 0.5: 1, 0.25: 1, 0.1: 1, 0.05: 1, 0.01: 1}

        # Calling
        result = app.lib.funcs.calculate_change(
            ammount=1.91, currency=self.base_currency
        )

        # Testing
        assert expected == result

    def nothing_return(self):
        """
        Invalid inputs
        """
        # Setup
        expected = {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 0, 0.05: 0, 0.01: 0}
        inputs = (0.00, -1.91, "asdfas", "¯\_(ツ)_/¯")  # noqa: W605

        # Calling & Testing
        for value in inputs:
            result = app.lib.funcs.calculate_change(ammount=value)
            assert expected == result

    def all_but_nth_coin_and_up(self):
        """
        One of each coin up to N coin
        """
        # Setup
        input_and_expecteds = (
            (0.91, {1.0: 0, 0.5: 1, 0.25: 1, 0.1: 1, 0.05: 1, 0.01: 1}),
            (0.41, {1.0: 0, 0.5: 0, 0.25: 1, 0.1: 1, 0.05: 1, 0.01: 1}),
            (0.16, {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 1, 0.05: 1, 0.01: 1}),
            (0.06, {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 0, 0.05: 1, 0.01: 1}),
            (0.01, {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 0, 0.05: 0, 0.01: 1}),
        )

        # Calling & Testing
        for value, expected in input_and_expecteds:
            result = app.lib.funcs.calculate_change(
                ammount=value, currency=self.base_currency
            )
            assert expected == result

    def two_of_each_coin_summed(self):
        """
        Two of everything summed up but returned in least amount of coin
        """
        expected = {1.0: 3, 0.5: 1, 0.25: 1, 0.1: 0, 0.05: 1, 0.01: 2}
        result = app.lib.funcs.calculate_change(
            ammount=3.82, currency=self.base_currency
        )
        assert expected == result

    def nine_of_each_coin_summed(self):
        """
        Nine of everything summed up but returned in least amount of coin
        """
        expected = {1.0: 17, 0.5: 0, 0.25: 0, 0.1: 1, 0.05: 1, 0.01: 4}
        result = app.lib.funcs.calculate_change(
            ammount=17.19, currency=self.base_currency
        )
        assert expected == result
