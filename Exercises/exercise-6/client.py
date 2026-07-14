import socket

host = "127.0.0.1"
port = 9999
try:
    mysocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # new socket (ipv4, tcp)
    mysocket.connect((host, port)) # connect to given Rhost and Rport
    print("Connected")
    message = mysocket.recv(1024) # receive on the initialized socket and max 1024 bytes
    print("Message received", message.decode()) # decode received data
    while True:
        message = input("Enter your message >  ")
        mysocket.sendall(message.encode('utf-8')) # sends encoded message in utf-8
        if message == "Q": # if user sends 'Q' asking for input will be closed and proceed to the finally
            break
finally:
    mysocket.close() # closes connection with server