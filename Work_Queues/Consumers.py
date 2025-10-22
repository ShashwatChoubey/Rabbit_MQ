import pymongo
import pika
import json
import time
from bson import ObjectId
import socket

url = "mongodb+srv://Shashwat:6cXGnNS9GVdy1xxh@cluster0.hgohndc.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = pymongo.MongoClient(url)
db = client["New"]
collection = db["Work_Queue"]
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue="workqueue", durable=True)

def callback(ch, method, properties, body):
    message = json.loads(body)
    message["_id"] = ObjectId(message["_id"])
    print(f"{socket.gethostname()} received: {message['_id']}")
    collection.insert_one(message)
    time.sleep(2)
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_qos(prefetch_count=1)
channel.basic_consume(
    queue="workqueue",
    on_message_callback=callback,
)

print("Waiting for message")
channel.start_consuming()
