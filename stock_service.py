# stock_service.py

import grpc  # Import gRPC library.
from concurrent import futures  # For running gRPC server concurrently.
import book_pb2  # Import protobuf messages.
import book_pb2_grpc  # Import gRPC stubs.

stock = {"Python Basics": 10, "AI Guide": 5}  # In-memory stock dict.

class StockServiceServicer(book_pb2_grpc.StockServiceServicer):  # Implement the gRPC service.
    def UpdateStock(self, request, context):  # RPC method to update stock.
        title = request.title  # Get title from request.
        amount = request.amount  # Get amount from request.
        if title in stock and stock[title] >= amount:  # Check if enough stock.
            stock[title] -= amount  # Deduct amount.
            return book_pb2.Response(success=True)  # Return success.
        return book_pb2.Response(success=False)  # Return failure.

server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))  # Create gRPC server.
book_pb2_grpc.add_StockServiceServicer_to_server(StockServiceServicer(), server)  # Add servicer.
server.add_insecure_port('[::]:50051')  # Listen on port 50051.
server.start()  # Start server.
print("Stock Service running on port 50051")  # Print status.
server.wait_for_termination()  # Keep running.
