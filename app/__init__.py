from flask import Flask
import mysql.connector
from .config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    def get_db_connection():
        return mysql.connector.connect(
            host=app.config['MYSQL_HOST'],
            user=app.config['MYSQL_USER'],
            password=app.config['MYSQL_PASSWORD'],
            database=app.config['MYSQL_DB'],
            port=app.config.get('MYSQL_PORT', 3307)
        )

    app.config['get_db_connection'] = get_db_connection

    from .routes import init_routes
    init_routes(app)

    return app