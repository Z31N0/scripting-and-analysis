import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # new socket (ipv4, tcp)
server.bind((SERVER_IP, SERVER_PORT)) # I want to listen for incoming connections on this IP and port.
server.listen(5) # server listens with maximum 5 queued connections

print("[*] Server listening on %s:%d" % (SERVER_IP, SERVER_PORT)) # prints 'listening with placeholders ip and port'
client,addr = server.accept()
client.send("[*] Im a server accepting connections on port 9999...".encode()) # connection established message
print("[*] Client connected %s:%d" % (addr[0], addr[1])) # gets a tuple from the server.accept message and the tuple contains ip than port

while True:
    request = client.recv(1024).decode() # receive and decode on the initialized socket and max 1024 bytes
    print("[*] Received request: %s" % request)
    if request == "Q": # if user sends 'Q' it breaks loop and proceed to closing client and server connection
        break
    else:
        client.send(bytes("ACK", "utf-8")) # server sends an ACK (Acknowledgment) message to indicate that it received the client's request and is acknowledging it.

client.close()
server.close()
