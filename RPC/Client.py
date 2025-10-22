

import pymongo
import pika
from bson import ObjectId
from faker import Faker
import random
import time

fake = Faker()


url = "mongodb+srv://Shashwat:6cXGnNS9GVdy1xxh@cluster0.hgohndc.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = pymongo.MongoClient(url)  
db = client['New']
collection = db['RPC']


connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

result = channel.queue_declare(queue='', exclusive=True)
callback_queue = result.method.queue


response = None
corr_id = None

def on_response(ch, method, props, body):
    global response
    if props.correlation_id == corr_id:
        response = body

channel.basic_consume(
    queue=callback_queue,
    on_message_callback=on_response,
    auto_ack=True
)

def calculate(num):
    global response, corr_id
    response = None
    corr_id = str(ObjectId())  

   
    channel.basic_publish(
        exchange='',
        routing_key='rpc',
        properties=pika.BasicProperties(
            reply_to=callback_queue,
            correlation_id=corr_id
        ),
        body=str(num)
    )

    while response is None:
        connection.process_data_events(time_limit=1)

    return int(response.decode())


for i in range(50):
    a = random.randint(1, 10)
    factorial_result = calculate(a)
    doc = {
        "name": fake.name(),
        "digit": a,
        "factorial": factorial_result
    }
    collection.insert_one(doc)
  
    time.sleep(0.1)  
