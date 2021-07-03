# Standard imports
import logging

# Application imports
import app
import config


LOGGER = logging.getLogger(__name__)

if __name__ == "__main__":
    LOGGER.info("Application starting")
    app.app.run(
        host=config.CONF["app"]["host"],
        port=config.CONF["app"]["port"],
        debug=config.CONF["app"]["debug"],
    )
