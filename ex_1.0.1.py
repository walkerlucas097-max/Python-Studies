#A HTTP Request in Python

#Import the socket library to create a TCP connection.
import socket

#Creating a socket.
mysocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#Connecting to the server.
mysocket.connect(('data.pr4e.org', 80))
#Make the GET request to get the data you want. #HTTP requests always first send then receive.
cmd = 'GET http://data.pr4e.org/romeo.txt HTTP/1.0\r\n\r\n'.encode()
#Sends the HTTP request.
mysocket.send(cmd)

#Receive data from the server until no more data arrives.
while True:
    #.recv(512) reads up to 512 bytes from the socket.
    data = mysocket.recv(512)
    #When len(data) < 1, the server is done sending data.
    if (len(data) < 1):
        #If condition above become true, break will exit the loop.
        break
    #Decode the raw bytes and print the text.
    print(data.decode(),end='')
#Close the socket to free system resources.
mysocket.close()