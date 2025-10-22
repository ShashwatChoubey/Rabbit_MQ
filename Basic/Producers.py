import pymongo
import pika
import json
import psutil
import time


client = pymongo.MongoClient("mongodb://localhost:27017")
db = client["DUMMY"]
collection = db["dummydata"]

connect = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
channel = connect.channel()
channel.queue_declare(queue="m_t_a")
start_cpu = psutil.cpu_percent(interval=1)
start_mem = psutil.virtual_memory().used / (1024 * 1024)  
start_time = time.time()


for i in collection.find():
    i["_id"] = str(i["_id"])  
    document = json.dumps(i)
    channel.basic_publish(exchange="", routing_key="m_t_a", body=document)  

   

connect.close()
end_cpu = psutil.cpu_percent(interval=1)
end_mem = psutil.virtual_memory().used / (1024 * 1024)
end_time = time.time()
print(f"🧠 RAM Used Before: {start_mem:.2f} MB")
print(f"🧠 RAM Used After: {end_mem:.2f} MB")
print(f"⚙️  CPU Usage Before: {start_cpu}%")
print(f"⚙️  CPU Usage After: {end_cpu}%")
print(f"⏱️  Time taken: {end_time - start_time:.2f} seconds")


