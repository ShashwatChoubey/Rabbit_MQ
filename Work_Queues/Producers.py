import pika
import pymongo
import json
import psutil
import time
from bson import ObjectId
client = pymongo.MongoClient("localhost")
db = client["DUMMY"]
collection = db["dummy_for_work_queue"]
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue="workqueue",durable=True)
start_cpu = psutil.cpu_percent(interval=1)
start_mem = psutil.virtual_memory().used / (1024 * 1024)  
start_time = time.time()
for i in  collection.find():
     i["_id"] = str(i["_id"])
     message = json.dumps(i)
     channel.basic_publish(
          exchange="",
          routing_key="workqueue",
          body=message,
          properties=pika.BasicProperties(
               delivery_mode=2
          )
     )
connection.close()
end_cpu = psutil.cpu_percent(interval=1)
end_mem = psutil.virtual_memory().used / (1024 * 1024)
end_time = time.time()
print(f"🧠 RAM Used Before: {start_mem:.2f} MB")
print(f"🧠 RAM Used After: {end_mem:.2f} MB")
print(f"⚙️  CPU Usage Before: {start_cpu}%")
print(f"⚙️  CPU Usage After: {end_cpu}%")
print(f"⏱️  Time taken: {end_time - start_time:.2f} seconds")