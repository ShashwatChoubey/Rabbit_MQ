import pymongo
import pika
import json
from bson import ObjectId

mongo_url = "mongodb+srv://Shashwat:6cXGnNS9GVdy1xxh@cluster0.hgohndc.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
atlasclient = pymongo.MongoClient(mongo_url)
atlas_db = atlasclient["New"]
atlas_collection = atlas_db["Basic"]

connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
channel = connection.channel()
channel.queue_declare(queue="m_t_a")

def callback(ch, method, properties, body):
    message = json.loads(body)
    message["_id"] = ObjectId(message["_id"])  
    atlas_collection.replace_one(
    {"_id": ObjectId(message["_id"])},
    message,
    upsert=True
)

channel.basic_consume(
    queue="m_t_a",
    on_message_callback=callback,
    auto_ack=True
)
print("Waiting for message")
channel.start_consuming()
