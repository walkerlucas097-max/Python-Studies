#Handling webpages like a file.

#Libraries
import urllib.request, urllib.parse, urllib.error

#Open the URL and return a file-like handle for reading the data.
fhand = urllib.request.urlopen('http://data.pr4e.org/romeo.txt')

#Dictionary that will store word counts.
counts = dict()
#Read the page line by line, decode bytes to string, and split into words.

for line in fhand:
    words = line.decode().split()
    #Adds and counts each word using get() to the dictionary with a default value of 0.
    for word in words:
        counts[word] = counts.get(word, 0) + 1
print(counts)