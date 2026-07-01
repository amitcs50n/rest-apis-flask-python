import uuid
from flask import Flask, request
from flask_smorest import abort, Blueprint
from flask import Flask
from flask_smorest import Api
from db import stores, items
from flask.views import MethodView
from schemas import StoreSchema


blp = Blueprint("stores", __name__, description="Operation on store")

@blp.route("/store/<string:store_id>")
class Store(MethodView):
    @blp.response(200, StoreSchema)
    def get(self, store_id):
        try:
            # Here you might also want to add the items in this store
            # We'll do that later on in the course
            return stores[store_id]
        except KeyError:
            abort(404, message="Store not found")


    def delete(self, store_id):
        try:
            del stores[store_id]
            return {"message": "Item deleted."}
        except KeyError:
            abort(404, message="Item not found.")



@blp.route("/store")
class StoreList(MethodView):
    blp.response(200, StoreSchema(many=True))
    def get(self):
        return stores.values()

    @blp.arguments(StoreSchema)
    @blp.response(200, StoreSchema)
    def post(self, store_data):
        for store in stores.values():
            if store_data["name"] == store["name"]:
                abort(400, message=f"Store already exists.")

        store_id = uuid.uuid4().hex
        store = {**store_data, "id": store_id}
        stores[store_id] = store

        return store