import json
import os
from pathlib import Path

import pika
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker

from .db import engine
from .models import Base, Orders

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)
# database factory
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
queue = os.getenv("QUEUE")


# rabbit mq consumer here.
def billing_storage(ch, method, properties, body):
    session = Session()
    data = json.loads(body)
    orders = Orders(
        user_id=data["user_id"],
        number_of_items=data["number_of_items"],
        total_amount=data["total_amount"],
    )
    session.add(orders)
    session.commit()


def get_message_from_queue():
    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()
    channel.queue_declare(queue=queue)
    channel.basic_consume(
        queue=queue, on_message_callback=billing_storage, auto_ack=True
    )
    channel.start_consuming()
