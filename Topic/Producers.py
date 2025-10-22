import pymongo
import pika
import json
import random

client = pymongo.MongoClient('localhost')
db = client["DUMMY"]
collection = db["topic"]


connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()


channel.exchange_declare(exchange='flexible', exchange_type='topic')

for i in collection.find():
    i["_id"] = str(i["_id"])  

    sport = i.get("sport")
    team = i.get("team")
    event = i.get("event")

    message = json.dumps(i)

    
    routing_key = [
        f"{sport}",
        f"{sport}.{team}",
        f"{team}.{event}",
        f"{sport}.{team}.{event}"
    ]

  
    key = random.choice(routing_key)

    channel.basic_publish(
        exchange='flexible',
        routing_key=key,
        body=message
    )

connection.close()
