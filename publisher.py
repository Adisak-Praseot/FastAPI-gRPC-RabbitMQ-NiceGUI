# publisher.py


import pika # RabbitMQ client library


connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
# pika.BlockingConnection provides a synchronous (blocking) API to RabbitMQ.
# Your code waits for each operation (publish, consume, ack) to finish before moving on.


channel = connection.channel()


channel.queue_declare(queue='hello')

channel.basic_publish(exchange='', routing_key='hello', body="hello_world msg #5")
print("[x] Sent hello_world")
connection.close()