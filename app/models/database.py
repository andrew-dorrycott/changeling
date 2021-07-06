# Third party imports
import sqlalchemy
import sqlalchemy.ext.declarative
import sqlalchemy.orm

# Application imports
import config


def load_db(config):
    """
    Creates a SQLAlchemy session to be used by the controllers

    :param config: Configuration information provided by :meth:load_config
    :type config: dict
    :returns: SQLAlchemy Session
    :rtype: sqlalchemy.orm.session.Session
    """
    engine = sqlalchemy.create_engine(
        config.CONF["postgresql"]["sqlalchemy_uri"].format(
            **config.CONF["postgresql"]
        )
    )
    Session = sqlalchemy.orm.sessionmaker(bind=engine)
    return Session()


def init_db(base, engine):
    """
    Creates the tables in the database if they don't exist.

    :returns: Nothing
    :rtype: None
    """
    base.metadata.create_all(bind=engine)


ENGINE = sqlalchemy.create_engine(
    config.CONF["postgresql"]["sqlalchemy_uri"].format(
        **config.CONF["postgresql"]
    )
)
SESSION = sqlalchemy.orm.scoped_session(
    sqlalchemy.orm.sessionmaker(autocommit=False, autoflush=False, bind=ENGINE)
)
BASE = sqlalchemy.ext.declarative.declarative_base()
BASE.query = SESSION.query_property()
