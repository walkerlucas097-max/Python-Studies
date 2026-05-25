#Calling a JSON API. In this assignment you will write a Python program that will prompt for a location, contact a web service and retrieve JSON for the web service and parse that data, and retrieve the first plus_code from the JSON. An Open Location Code is a textual identifier that is another form of address based on the location of the address. To call the API, you need to provide the address that you are requesting as the q= parameter that is properly URL encoded using the urllib.parse.urlencode() function as shown in "http://www.py4e.com/code3/opengeo.py"

import urllib.request, urllib.parse
import json

api = 'https://py4e-data.dr-chuck.net/opengeo?'

while True:
    address = input('Enter location: ')
    if len(address) < 1: break

    address = address.strip()
    parms = dict()
    parms['q'] = address

    url = api + urllib.parse.urlencode(parms)
    print('Retrieving:', url)
    
    web = urllib.request.urlopen(url)
    data = web.read().decode()
    js = json.loads(data)
        
    pc = js['features'][0]['properties']['plus_code']
    print('Plus code of ' + address + ':', pc)