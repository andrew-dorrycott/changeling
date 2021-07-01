# Standard imports
import logging

# Application imports
import app
import config


LOGGER = logging.getLogger(__name__)

if __name__ == "__main__":
    LOGGER.info("Application starting")
    app.app.run(
        host=config.config["app"]["host"],
        port=config.config["app"]["port"],
        debug=config.config["app"]["debug"],
    )
