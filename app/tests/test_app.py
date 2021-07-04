# -*- coding: utf-8 -*-

# Third party imports
import flask

# Application imports
import app.app


class TestConfig:
    def test_app(self):
        # Testing
        assert isinstance(app.app.app, flask.Flask)
