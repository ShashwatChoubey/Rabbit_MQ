import pymongo
import pika
from bson import ObjectId
import json

url = "mongodb+srv://Shashwat:6cXGnNS9GVdy1xxh@cluster0.hgohndc.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = pymongo.MongoClient(url)
db = client["New"]
collection = db["Volleyball"]

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()


channel.exchange_declare(exchange='flexible', exchange_type='topic')


rname = channel.queue_declare(queue='', exclusive=True)
q_name = rname.method.queue 


channel.queue_bind(exchange='flexible', queue=q_name, routing_key="volleyball.#")

def callback(ch, method, properties, body):
    message = json.loads(body)
    message["_id"] = ObjectId(message["_id"])
    collection.insert_one(message)

channel.basic_consume(
    queue=q_name,
    on_message_callback=callback,
    auto_ack=True
)

print("Waiting for messages")
channel.start_consuming()
