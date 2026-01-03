import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = ''        # Listen on all interfaces
port = 12345

server_socket.bind((host, port))
server_socket.listen(5)

print("Server started. Waiting for client connection...")

client_socket, client_address = server_socket.accept()
print("Client connected from:", client_address)

received_data = client_socket.recv(1024)
message = received_data.decode('utf-8')
print("Received from client:", message)

response = "Hello Client! Server received your message."
client_socket.send(response.encode('utf-8'))

client_socket.close()
server_socket.close()
print("Server closed connection.")