#In this assignment you will write a Python program that will prompt for a URL, read the JSON data from that URL using urllib and then parse and extract the comment counts from the JSON data, compute the sum of the numbers in the file and display the sum.

import urllib.request, urllib.error, urllib.parse
import json

url = 'https://py4e-data.dr-chuck.net/comments_2322301.json'
key = urllib.request.urlopen(url).read()

info = json.loads(key)

num = (info['comments'])

lst = []
    
for s in num:
    total = (s['count'])
    lst.append(total)

print(sum(lst))