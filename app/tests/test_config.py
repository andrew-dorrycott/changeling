# -*- coding: utf-8 -*-

# Application imports
import config


class TestConfig:
    def test_load(self):
        # Calling
        results = config.load_config()

        # Testing
        assert isinstance(results, dict)
