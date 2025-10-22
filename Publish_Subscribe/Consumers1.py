import pika
import pymongo
import json
from bson import ObjectId

url = "mongodb+srv://Shashwat:6cXGnNS9GVdy1xxh@cluster0.hgohndc.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = pymongo.MongoClient(url)
db = client["New"]
collection = db["PB1"]

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.exchange_declare(exchange='loggers', exchange_type='fanout')
randomname = channel.queue_declare(queue='', exclusive=True)
queue_name = randomname.method.queue
channel.queue_bind(exchange='loggers', queue=queue_name)

def callback(ch, method, properties, body):
    print("Received message")
    message = json.loads(body)
    message["_id"] = ObjectId(message["_id"])
    collection.insert_one(message)
    
channel.basic_consume(
    queue=queue_name,
    on_message_callback=callback,
    auto_ack=True
)

print("Waiting for messages")
channel.start_consuming()
