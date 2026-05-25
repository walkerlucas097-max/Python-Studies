#Retriving info from a webpage.

#Libraries.
import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup

#Promps user for URL, access URL if user press Enter key.
url = input('Enter URL: ')
if len(url) < 1:
    url = 'https://freekidsbooks.org/roy-the-annoying/'

#Opens and reads all data from the URL.
html = urllib.request.urlopen(url).read()

#Objetive that now contains the html page parsed through BS.
soup = BeautifulSoup(html, 'html.parser')

#Retrieve all of the anchor tags.
#"soup('a')" = Finds all anchor tags on the page. "tags" now contains a list of all links.
tags = soup('a') #soup('a') is shorthand for soup.find_all('a').
#Goes through each anchor tag one by one.
for tag in tags:
    #href is the att where URL is stored. *If there is a tag but no href print none. (href>key | url>value)
    print(tag.get('href', None))