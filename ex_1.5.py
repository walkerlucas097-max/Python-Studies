#In this assignment you will write a Python program that should prompt for a URL, read the XML data from that URL using urllib and then parse and extract the comment counts from the XML data, compute the sum of the numbers in the file. The data consists of a number of names and comment counts in XML. You are to look through all the <comment> tags and find the <count> values sum the numbers. To make the code a little simpler, you can use an XPath selector string to look through the entire tree of XML for any tag named 'count' with the following line of code: "counts = tree.findall('.//count')"

import xml.etree.ElementTree as ET #Libraries.
import urllib.request, urllib.error, urllib.parse

url = 'https://py4e-data.dr-chuck.net/comments_2322300.xml' #URL to be worked upon.
xml = urllib.request.urlopen(url).read() #Connects, opens and reads the web with XML content.

tree = ET.fromstring(xml) #Parses the XML data.

lst = [] #Create an empty list to store new data.

counts = tree.findall('.//count') #Find all the values of the tags with <count>.
for tag in counts: #Itaration throught all the tags.
    number = int(tag.text) #Convert .text to integer.
    lst.append(number) #Stores new integers to the list.
    
result = sum(lst) #Summarizes all tag values.

print(result)