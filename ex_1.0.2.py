#Using URLLIB library.

#Libraries
import urllib.request, urllib.parse, urllib.error

#Creating a handle to open and access the data like a socket.
fhand = urllib.request.urlopen('http://data.pr4e.org/romeo.txt')
#Reading the data.
for line in fhand:
    #Printing, decoding and organizing.
    print(line.decode().strip())