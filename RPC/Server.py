

import pika
import math

def factorial(n):
    try:
        n = int(n)
        return math.factorial(n)
    except:
        return -1  


connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='rpc')


def on_request(ch, method, props, body):
    n = int(body.decode())
   
    response = str(factorial(n))
  

    ch.basic_publish(
        exchange='',
        routing_key=props.reply_to,
        properties=pika.BasicProperties(correlation_id=props.correlation_id),
        body=response
    )

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue='rpc', on_message_callback=on_request)

channel.start_consuming()
