import json
import os

import pika
from apiflask import APIBlueprint, Schema
from apiflask.fields import Integer
from flask import request
from flask.json import jsonify

routing_key = os.getenv("ROUTING_KEY")
remote_ip = os.getenv("RABBIT_HOST")
remote_port = os.getenv("RABBIT_PORT")
remote_user = os.getenv("RABBIT_USER")
remote_user_pass = os.getenv("RABBIT_USER_PASS")

Billing = APIBlueprint("Billing", __name__, url_prefix="/api/billing")


class OrderSchema(Schema):
    id = Integer(dump_only=True)
    user_id = Integer()
    number_of_items = Integer()
    total_amount = Integer()


@Billing.route("", methods=["POST"])
@Billing.input(OrderSchema)
@Billing.doc(summary="Send Bill to Queue")
def send_bill(json_data):
    Credentials = pika.PlainCredentials(remote_user, remote_user_pass)
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(remote_ip, int(remote_port), "/", Credentials)
        )
        channel = connection.channel()
        channel.queue_declare(queue=routing_key)

        channel.basic_publish(
            exchange="",
            routing_key=routing_key,
            body=json.dumps(json_data),
            properties=pika.BasicProperties(
                content_type="application/json",
                delivery_mode=2,
            ),
        )
        connection.close()
        return jsonify({"message": "message sent successfully"}), 202
    except Exception as e:
        return jsonify({"errro[api-gateway]": str(e)}), 500
