"""Flask app factory forked from https://github.com/cdagli/flask-api-starter.
Upstream author: cdagli. MIT license (see LICENSE).
Upstream used Flask + SQLAlchemy with Author(name, surname) and Book(title, year, author_id FK); this fork persists to SQLite
and adds pagination + explicit validation.
"""
from flask import Flask
from flask_restful import Api
from .db import db
from .resources import ItemListResource, ItemResource, ItemCountResource

def create_app(uri="sqlite:///app.db"):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = uri
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    api = Api(app)
    api.add_resource(ItemCountResource, "/api/meta/count", endpoint="count")
    api.add_resource(ItemListResource, "/api", endpoint="list")
    api.add_resource(ItemResource, "/api/<int:id>", endpoint="item")
    with app.app_context(): db.create_all()
    return app
