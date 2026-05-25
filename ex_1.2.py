#Scraping Numbers from HTML using BeautifulSoup. In this assignment you will write a Python program. The program will use urllib to read the HTML from the data files below, and parse the data, extracting numbers and compute the sum of the numbers in the file. The file is a table of names and comment counts. You can ignore most of the data in the file except for lines like the following: <tr><td>Modu</td><td><span class="comments">90</span></td></tr>. You are to find all the <span> tags in the file and pull out the numbers from the tag and sum the numbers. Look at the sample code provided. It shows how to find all of a certain kind of tag, loop through the tags and extract the various aspects of the tags. You need to adjust this code to look for span tags and pull out the text content of the span tag, convert them to integers and add them up to complete the assignment.

#Libraries/Modules used.
import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup

#URL intend to be read. #HTML opens and read the URL.
url = 'https://py4e-data.dr-chuck.net/comments_2322298.html'
html = urllib.request.urlopen(url).read()

#Parse the html for easy comprehension.
soup = BeautifulSoup(html, 'html.parser')

#Retrieve all of the span tags, span is now a list of span elements.
spans = soup('span')

total = 0

#Goes through each span in the list. #Converts the content in the tag ">90</span>" into a integer and adds to total.
for span in spans:
    total = total + int(span.text)

print(total)