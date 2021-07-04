# -*- coding: utf-8 -*-

# Standard imports
import collections

# Application imports
import lib
import models


class TestAlgorithm:
    def setup(self):
        self.base_currency = models.currency.Currency.get(1)

    def test_exactly_1_of_everything(self):
        """
        This test is critical to ensure we don't run into the Python precision
        issue. Without it, the penny is lost and only 1.90 is returned
        """
        # Setup
        expected_coin = {1.0: 1, 0.5: 1, 0.25: 1, 0.1: 1, 0.05: 1, 0.01: 1}
        expected = collections.OrderedDict(
            (self.base_currency["coins"][key], value)
            for key, value in expected_coin.items()
        )

        # Calling
        result = lib.funcs.calculate_change(
            amount=1.91, currency=self.base_currency
        )

        # Testing
        assert expected == result

    def test_no_currency(self):
        """
        Invalid inputs
        """
        # Setup
        expected = collections.OrderedDict()

        # Calling
        result = lib.funcs.calculate_change()

        # Testing
        assert expected == result

    def test_nothing_return(self):
        """
        Invalid inputs
        """
        # Setup
        expected_coin = {1.0: 0, 0.5: 0, 0.25: 0, 0.1: 0, 0.05: 0, 0.01: 0}
        expected = collections.OrderedDict(
            (self.base_currency["coins"][key], value)
            for key, value in expected_coin.items()
        )
        inputs = (0.00, -1.91, -1)

        # Calling & Testing
        for value in inputs:
            result = lib.funcs.calculate_change(
                amount=value, currency=self.base_currency
            )
            assert expected == result

    def test_all_but_nth_coin_and_up(self):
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
        for value, expected_coin in input_and_expecteds:
            expected = collections.OrderedDict(
                (self.base_currency["coins"][key], value)
                for key, value in expected_coin.items()
            )
            result = lib.funcs.calculate_change(
                amount=value, currency=self.base_currency
            )
            assert expected == result

    def test_two_of_each_coin_summed(self):
        """
        Two of everything summed up but returned in least amount of coin
        """
        expected_coin = collections.OrderedDict(
            {1.0: 3, 0.5: 1, 0.25: 1, 0.1: 0, 0.05: 1, 0.01: 2}
        )
        expected = collections.OrderedDict(
            (self.base_currency["coins"][key], value)
            for key, value in expected_coin.items()
        )
        result = lib.funcs.calculate_change(
            amount=3.82, currency=self.base_currency
        )
        assert expected == result

    def test_nine_of_each_coin_summed(self):
        """
        Nine of everything summed up but returned in least amount of coin
        """
        expected_coin = collections.OrderedDict(
            {1.0: 17, 0.5: 0, 0.25: 0, 0.1: 1, 0.05: 1, 0.01: 4}
        )
        expected = collections.OrderedDict(
            (self.base_currency["coins"][key], value)
            for key, value in expected_coin.items()
        )
        result = lib.funcs.calculate_change(
            amount=17.19, currency=self.base_currency
        )
        assert expected == result
