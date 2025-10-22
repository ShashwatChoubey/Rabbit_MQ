import pymongo
import pika
import json
client = pymongo.MongoClient('localhost')
db = client["DUMMY"]
collection = db["dummy_routing"]
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.exchange_declare(exchange='filtering',exchange_type='direct')
for i in  collection.find():
    i["_id"] = str(i["_id"])
    key = i["name"]
    message = json.dumps(i)
    channel.basic_publish(
        exchange='filtering',routing_key=key,body=message
    )
connection.close()
