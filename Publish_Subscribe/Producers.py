import pymongo
import pika
import json
from bson import ObjectId

client = pymongo.MongoClient('localhost')
db = client["DUMMY"]
collection = db["dummy_50"]


connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.exchange_declare(exchange='loggers', exchange_type='fanout')


for i in collection.find():
    i["_id"] = str(ObjectId()) 
    message = json.dumps(i)
    channel.basic_publish(exchange='loggers', routing_key='', body=message)

connection.close()
