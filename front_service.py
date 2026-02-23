# front_service.py

from fastapi import FastAPI, Form  # Import FastAPI and Form for POST data.
import grpc  # Import gRPC for client.
import book_pb2  # Import protobuf messages.
import book_pb2_grpc  # Import gRPC stubs.
import pika  # Import pika for RabbitMQ.

app = FastAPI()  # Create FastAPI app.

def publish_to_queue(message):  # Function to publish message to queue.
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))  # Connect to RabbitMQ.
    channel = connection.channel()  # Create channel.
    channel.queue_declare(queue='orders')  # Declare queue (idempotent).
    channel.basic_publish(exchange='', routing_key='orders', body=message)  # Publish to default exchange with routing_key=queue.
    connection.close()  # Close connection.

@app.post("/order")  # POST endpoint for orders.
def place_order(title: str = Form(...), amount: int = Form(...)):  # Get title and amount from form.
    channel = grpc.insecure_channel('localhost:50051')  # Connect to gRPC Stock Service.
    stub = book_pb2_grpc.StockServiceStub(channel)  # Create gRPC stub.
    request = book_pb2.BookOrder(title=title, amount=amount)  # Create protobuf request.
    response = stub.UpdateStock(request)  # Call gRPC RPC.
    if response.success:  # If success.
        message = f"{title}:{amount}".encode()  # Create simple string message as bytes.
        publish_to_queue(message)  # Publish to RabbitMQ.
        return {"status": "Order placed"}  # Return success to client.
    return {"status": "Insufficient stock"}  # Return failure.
