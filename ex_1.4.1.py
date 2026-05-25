#XML 2

import xml.etree.ElementTree as ET

IDs = '''
<stuff>
    <users>
        <user x="Bravo">
            <id>001</id>
            <name>Yan</name>
        </user>
        <user x="Delta">
            <id>009</id>
            <name>Brent</name>
        </user>
    </users>
</stuff>'''

stuff = ET.fromstring(IDs)
lst = stuff.findall('users/user')
print('User count:', len(lst))

for item in lst:
    print('Name:', item.find('name').text)
    print('ID:', item.find('id').text)
    print('Attribute:', item.get("x"))