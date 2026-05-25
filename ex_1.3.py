#In this assignment you will write a Python program that will use urllib to read the HTML from the data files below, extract the href= vaues from the anchor tags, scan for a tag that is in a particular position relative to the first name in the list, follow that link and repeat the process a number of times and report the last name you find. Find the link at position 18 (the first name is 1). Follow that link. Repeat this process 7 times. The answer is the last name that you retrieve. Hint: The first character of the name of the last page that you will load is: L. The web pages tweak the height between the links and hide the page after a few seconds to make it difficult for you to do the assignment without writing a Python program. But frankly with a little effort and patience you can overcome these attempts to make it a little harder to complete the assignment without writing a Python program. But that is not the point. The point is to write a clever Python program to solve the program.

#Libries
import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup

url = 'http://py4e-data.dr-chuck.net/known_by_Kaylum.html' #Defines the FIRST URL.
html = urllib.request.urlopen(url).read() #Connects, opens and reads the whole URL.

soup = BeautifulSoup(html, 'html.parser') #Parsers the whole html.

tags = soup('a') #Creates a list of tags "<>".
for tag in tags: #Iterates using tag in the list.
    print(tag.get('href', None)) #('href', None) Says: print only values from tags 'a' with href, without href print None.
    
url = input("Enter URL: ") #Prompts for a NEW URL.
count = int(input("Enter count repetition: ")) #Prompts and converts from string to int the number of times the repetition will happen.
position = int(input("Enter URL position: ")) #Prompts and converts from string to int the position of the URL.

for i in range(count): #Iterates accoring to the range count inserted by the user.
    print("Retrieving:", url)
    html = urllib.request.urlopen(url).read() #Connects, opens and reads the whole URL again, because with each iteraction with a new page, it opens another one requiring the same navegation again.
    soup = BeautifulSoup(html, 'html.parser') #Parsers the new page again.
    
    tags = soup('a') #Creates a new list of tags <a> with the CURRENT PAGE INSIDE THE LOOP.
    
    url = tags[position - 1].get('href', None) #Lists starts at index 0, [position - 1] means we subtract 1 to match the user's 1º-view position.