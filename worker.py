# worker.py

import pika  # Import pika for RabbitMQ.

def callback(ch, method, properties, body):  # Callback for message consumption.
    message = body.decode()  # Decode bytes to string.
    title, amount = message.split(':')  # Parse title and amount.
    print(f"Fulfilled order for {title} x {amount}")  # Simulate processing.
    ch.basic_ack(delivery_tag=method.delivery_tag)  # Acknowledge message.

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))  # Connect to RabbitMQ.
channel = connection.channel()  # Create channel.
channel.queue_declare(queue='orders')  # Declare queue.
channel.basic_consume(queue='orders', on_message_callback=callback)  # Consume from queue.
print("Worker waiting for orders")  # Print status.
channel.start_consuming()  # Start consuming.
