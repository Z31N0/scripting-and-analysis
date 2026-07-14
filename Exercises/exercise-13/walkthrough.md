# Lucky 13
## HOF
In Python, Higher Order Functions ([HOFs](https://www.geeksforgeeks.org/higher-order-functions-in-python/)) play an important role in functional programming and allow for writing more modular, reusable and readable code. A Higher-Order Function is a function that either:
- Takes another function as an argument
- Returns a function as a result
### Map
Early on, we began with procedural programming.
We later revealed Python is an object oriented programming language.
We saw hints of functional programming, where functions have side effects without a return value. We can illustrate this in the text editor window, type `code yell.py` and code as follows:
```python
def main():
    yell("This is SACA")

def yell(word):
    print(word.upper())

if __name__ == "__main__":
    main()
```
> Notice how the `yell` function is simply yelled.

Wouldn’t it be nice to yell a list of unlimited words? Modify your code as follows:

```python
def main():
    yell(["This", "is", "SACA"])

def yell(words):
    uppercased = []
    for word in words:
        uppercased.append(word.upper())
    print(*uppercased)

if __name__ == "__main__":
    main()
```
> Notice we accumulate the uppercase words, iterating over each of the words and “uppercasing” them. The uppercase list is printed utilizing the * to unpack it.

Removing the brackets, we can pass the words in as arguments. In the text editor window, code as follows:
```python
def main():
    yell("This", "is", "SACA")

def yell(*words):
    uppercased = []
    for word in words:
        uppercased.append(word.upper())
    print(*uppercased)

if __name__ == "__main__":
    main()
```
> Notice how `*words` allows for many arguments to be taken by the function.

`map` allows you to map a function to a sequence of values. In practice, we can code as follows:
```python
def main():
    yell("This", "is", "SACA")

def yell(*words):
    uppercased = map(str.upper, words)
    print(*uppercased)

if __name__ == "__main__":
    main()
```
> Notice how `map` takes two arguments. First, it takes a function we want applied to every element of a list. Second, it takes that list itself, to which we’ll apply the aforementioned function. Hence, all words in `words` will be handed to the `str.upper` function and returned to `uppercased`.

You can learn more in Python’s documentation of [map](https://docs.python.org/3/library/functions.html#map).

### Filter
Using Python’s `filter` function allows us to return a subset of a sequence for which a certain condition is true.
In the text editor window, code as follows:
```python
students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]


def is_gryffindor(s):
    return s["house"] == "Gryffindor"


gryffindors = filter(is_gryffindor, students)

for gryffindor in sorted(gryffindors, key=lambda s: s["name"]):
    print(gryffindor["name"])
```
> Notice how a function called `is_gryffindor` is created. This is our filtering function that will take a student `s`, and return `True` or `False` depending on whether the student’s house is Gryffindor. You can see the new `filter` function takes two arguments. First, it takes the function that will be applied to each element in a sequence—in this case, `is_gryffindor`. Second, it takes the sequence to which it will apply the filtering function—in this case, `students`. In `gryffindors`, we should see only those students who are in Gryffindor.

`filter` can also use lambda functions as follows:
```python
students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]

gryffindors = filter(lambda s: s["house"] == "Gryffindor", students)

for gryffindor in sorted(gryffindors, key=lambda s: s["name"]):
    print(gryffindor["name"])
```
> Notice how the same list of students is provided.

You can learn more in Python’s documentation of [filter](https://docs.python.org/3/library/functions.html#filter).

### Enumerate
We may wish to provide some ranking of each student. In the text editor window, code as follows:
```python
students = ["Hermione", "Harry", "Ron"]

for i in range(len(students)):
    print(i + 1, students[i])
```
> Notice how each student is enumerated when running this code.

Utilizing enumeration, we can do the same:
```python
students = ["Hermione", "Harry", "Ron"]

for i, student in enumerate(students):
    print(i + 1, student)
```
> Notice how enumerate presents the index and the value of each student.

You can learn more in Python’s documentation of [enumerate](https://docs.python.org/3/library/functions.html#enumerate).

## Extracting Geolocation and Metadata from Hosts, Images, and Browsers
Metadata consists of a series of tags that describe various information about a file. The information they store can vary widely depending on how the file was created and with what format, author, creation date, and operating system.

This chapter covers the main modules we have in Python for extracting information about a geolocation IP address, extracting metadata from images and documents, and identifying the web technology used by a website. Also, we will cover how to extract metadata for the Chrome and Firefox browsers and extract information related to downloads, cookies, and history data stored in the SQLite database.

This chapter will provide us with basic knowledge about different tools we’ll need to use to know the geolocation of a specific IP address and extract metadata from many resources, such as documents, images, and browsers.

### Extracting geolocation information
One way to obtain geolocation from an IP address or a domain is by using a service that provides location data such as the country, latitude, and longitude. Among the services that provide this information in an easy way, hackertarget.com is a popular service with quality location data ([https://hackertarget.com/geoip-ip-location-lookup](https://hackertarget.com/geoip-ip-location-lookup)). This service also provides a REST API for obtaining geolocation from an IP address using the [https://api.hackertarget.com/geoip/?q=8.8.8.8](https://api.hackertarget.com/geoip/?q=8.8.8.8) endpoint:
> IP: 8.8.8.8\
Country: United States\
State: N/A\
City: None\
Latitude: 37.751\
Longitude: -97.822

We can use similar services to get geolocation, such as [https://ip-api.com](https://ip-api.com). This service provides an endpoint to get geolocation by IP address: [http://ip-api.com/json/8.8.8.8](http://ip-api.com/json/8.8.8.8). In the following script, we are using this service and the requests module to obtain a JSON response with geolocation information. You can find the following code in the ip_geolocation.py file inside the geolocation folder:
```python
import requests
class IPGeolocation(object):
    def __init__(self, ip_address):
        self.latitude = ''
        self.longitude = ''
        self.country = ''
        self.city = ''
        self.time_zone = ''
        self.ip_address = ip_address
        self.get_location()
    def get_location(self):
        json_request = requests.get('http://ip-api.com/json/%s' % self.ip_address).json()
        print(json_request)
        if 'country' in json_request.keys():
            self.country = json_request['country']
        if 'countryCode' in json_request.keys():
            self.country_code = json_request['countryCode']
        if 'timezone' in json_request.keys():
            self.time_zone = json_request['timezone']
        if 'city' in json_request.keys():
            self.city = json_request['city']
        if 'lat' in json_request.keys():
            self.latitude = json_request['lat']
        if 'lon' in json_request.keys():
            self.longitude = json_request['lon']
if __name__ == '__main__':
    geolocation = IPGeolocation('151.101.1.168')
    print(geolocation.__dict__)
```
### Python modules for extracting geolocation information
Now that we have reviewed some services to obtain geolocation from the IP address, we are going to review the main modules that we find in Python to obtain this information. We’ll be working with the following modules:

- **geoip-python3**: Provides GeoIP functionality for Python (https://pypi.org/project/python-geoip-python3)
- **python-geoip-geolite2**: Provides access to the geolite2 database. This product includes GeoLite2 data created by MaxMind, available from http://www.maxmind.com
- **geoip2**: Provides access to the GeoIP2 web services and databases (https://github.com/maxmind/GeoIP2-python, https://pypi.org/project/geoip2/)
- **maxminddb-geolite2**: Provides a simple MaxMindDB reader extension (https://github.com/rr2do2/maxminddb-geolite2)

`geoip-python3` and `python-geoip-geolite2` can be installed using the following commands:
```ps
$ pip install python-geoip-python3
$ pip install python-geoip-geolite2
```

In the following script, we will obtain geolocation from an IP address using the lookup() method. You can find the following code in the geoip_python3.py file inside the geolocation folder:

```python
import argparse
import socket
from geoip import geolite2
import json
parser = argparse.ArgumentParser(description='Get IP Geolocation info')
parser.add_argument('--hostname', action="store", dest="hostname", required=True)
given_args = parser.parse_args()
hostname = given_args.hostname
ip_address = socket.gethostbyname(hostname)
print("IP address: {0}".format(ip_address))
geolocation = geolite2.lookup(ip_address)
if geolocation is not None:
    print('Country: ',geolocation.country)
    print('Time zone: ', geolocation.timezone)
    print('Location: ', geolocation.location)
```
Now we are going to review the `geoip2` module. We can install it with the following command:
```ps
$ pip install geoip2
```` 
In the following script, we are using this module to obtain geolocation from an IP address using the GeoLite2-City.mmdb database. You can find the following code in the geoip2_python3.py file inside the geolocation folder:
```python
import argparse
import geoip2.database
import socket
def geolocation(ip_address):
    with geoip2.database.Reader('GeoLite2-City.mmdb') as gi:
        rec = gi.city(ip_address)
        city = rec.city.name
        region = rec.subdivisions.most_specific.name
        country = rec.country.name
        continent = rec.continent.name
        latitue = rec.location.latitude
        longitude = rec.location.longitude
        print(f'[*] Target: {ip_address} Geo-located.')
        print(f'[+] {city}, {region}, {country}, {continent}')
        print(f'[+] Latitude: {latitue}, Longitude: {longitude}')
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Get IP Geolocation info')
    parser.add_argument('--hostname', action="store", dest="hostname",default='python.org')
    given_args = parser.parse_args()
    hostname = given_args.hostname
    ip_address = socket.gethostbyname(hostname)
    geolocation(ip_address)
```

> **EXTRA**

In the following example, the objective is to read a pcap file and obtain the geolocation of the packets involved in the communication. For this task, we are introducing a new module called `dpkt` ([https://pypi.org/project/dpkt](https://pypi.org/project/dpkt)), which allows you to read the packets inside a pcap file. You can find the following code in the `geolocation_packets_pcap.py` file inside the `geolocation` folder:
```python
import dpkt
import socket
import geoip2.database
import argparse
def geolocation(ip_address):
    try:
        with geoip2.database.Reader('GeoLite2-City.mmdb') as gi:
            rec = gi.city(ip_address)
            city = rec.city.name
            country = rec.country.name
            continent = rec.continent.name
            latitue = rec.location.latitude
            longitude = rec.location.longitude
            return f'{city}, {country}, {continent}, {latitue} {longitude}'
    except Exception as e:
        print(f'{"":>3}[-] Exception: {e.__class__.__name__}')
```
In the previous code, we define a function that accepts the IP address as a parameter and obtains the geolocation using the database `GeoLite2-City.mmdb`. We continue with a function that allows us to read each of the packets found in the pcap file and obtain the source and destination IP addresses:
```python
def read_pcap(pcap_file):
    for ts, buf in pcap_file:
        try:
            eth = dpkt.ethernet.Ethernet(buf)
            ip = eth.data
            src = socket.inet_ntoa(ip.src)
            dst = socket.inet_ntoa(ip.dst)
            print(f'[+] Src: {geolocation(src)} --> Dst: {geolocation(dst)}')
        except Exception as exception:
            print(f'{"":>3}[-] Exception: {exception}')
            pass
```
Finally, our main program allows asking the user for the input file and use the `dpkt` module to read the `pcap` file passed as a parameter.
```python
if __name__ == '__main__':
    parser = argparse.ArgumentParser(usage='python3 geo_print PCAP_FILE')
    parser.add_argument('--pcap', type=str,help="specify the name of the PCAP file")
    args = parser.parse_args()
    pcap = args.pcap
    with open(pcap, 'rb') as file:
        pcap = dpkt.pcap.Reader(file)
        read_pcap(pcap)
```
### Extracting metadata from images

In this section, we will review how to extract EXIF metadata from images with the PIL module. **EXchangeable Image File Format (EXIF)** is a specification that adds metadata to certain types of image formats. Typically, JPEG and TIFF images contain this type of metadata. EXIF tags usually contain camera details and settings used to capture an image but can also contain more interesting information such as author copyright and geolocation data.
In this section, we will review the PIL submodules for obtaining EXIF metadata from images.

__Introduction to EXIF and the PIL module__

One of the main modules that we find within Python for the processing and manipulation of images is the Python Imaging Library (PIL). The PIL module allows us to extract the metadata of images in EXIF format. We can install it with the following command:
```ps
$ pip install pillow
```
__Getting the EXIF data from an image__

First, we import the `PIL.image` and `PIL.TAGS` modules. PIL is an image-processing module in Python that supports many file formats and has a powerful image-processing capability. Then, we iterate through the results and print the values. In this example, to acquire the EXIF data, we can use the `_getexif()` method. You can find the following code in the get_exif_tags.py file in the exiftags folder:

```python
from PIL import Image
from PIL.ExifTags import TAGS
def get_exif_tags():
    ret = {}
    i = Image.open('images/image.jpg')
    info = i._getexif()
    for tag, value in info.items():
        decoded = TAGS.get(tag, tag)
        ret[decoded] = value
    return ret
print(get_exif_tags())
```

We can iterate on the previous script with functions that return EXIF tag metadata from a given image path. You can find the following code in the `extractDataFromImages.py` file in the `exiftags` folder:

```python
def get_exif_metadata(image_path):
    exifData = {}
    image = Image.open(image_path)
    if hasattr(image, '_getexif'):
        exifinfo = image._getexif()
        if exifinfo is not None:
            for tag, value in exifinfo.items():
                decoded = TAGS.get(tag, tag)
                exifData[decoded] = value
    decode_gps_info(exifData)
    return exifData
```

We could improve the information related to `GPSInfo` by decoding the information into latitude-longitude value format. The `convert_to_degress(values)` method allows us to convert the GPS coordinates stored in the EXIF into degrees in float format. In the `decode_gps_info(exif)` method, we provide an EXIF object as a parameter that contains information stored in a GPSInfo object, decode that information, and parse data related to `geo` references:

```python
def convert_to_degress(value):
    d = float(value[0])
    m = float(value[1])
    s = float(value[2])
    return d + (m / 60.0) + (s / 3600.0)

def decode_gps_info(exif):
    gpsinfo = {}
    if 'GPSInfo' in exif:
        for key in exif['GPSInfo']:
            decode = GPSTAGS.get(key,key)
            gpsinfo[decode] = exif['GPSInfo'][key]
        exif['GPSInfo'] = gpsinfo
        latitude = exif['GPSInfo']['GPSLatitude']
        latitude_ref = exif['GPSInfo']['GPSLatitudeRef']
        longitude = exif['GPSInfo']['GPSLongitude']
        longitude_ref = exif['GPSInfo']['GPSLongitudeRef']
        if latitude:
            latitude_value = convert_to_degress(latitude)
            if latitude_ref != 'N':
                latitude_value = -latitude_value
        else:
            return {}
        if longitude:
            longitude_value = convert_to_degress(longitude)
            if longitude_ref != 'E':
                longitude_value = -longitude_value
        exif['GPSInfo'] = {"Latitude" : latitude_value, "Longitude" : longitude_value}
```

> SIMPLIFY IT

Here are other modules that support EXIF data extraction, such as the ExifRead module ([https://pypi.org/project/ExifRead](https://pypi.org/project/ExifRead)). We can install this module with the following command:
```ps
$ pip install exifread
```
In this example, we are using this module to get the EXIF data. You can find the following code in the `simplify_exif.py` file in the `exiftags` folder:

```python
import exifread
file = open('images/image.jpg', 'rb')
tags = exifread.process_file(file)
for tag in tags.keys():
    print("Key: %s, value %s" % (tag, tags[tag]))
```
### Extracting metadata from PDF
Document metadata is a type of information that is stored within a file and is used to provide additional information about that file. This information could be related to the software used to create the document, the name of the author or organization, as well as the date and time the file was created or modified.

Each application stores metadata differently, and the amount of metadata that is stored in a document will almost always depend on the software used to create the document. In this section, we will review how to extract metadata from PDF documents with the PyPDF2 (not in this course) and PyMuPDF modules.

__Extracting metadata with PyMuPDF__

Another way to extract text from PDF documents is using the PyMuPDF module ([https://github.com/pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF)), which is available in the PyPi repository, and you can install it with the following command:
```ps
$ pip install PyMuPDF
```
Viewing document information and extracting text from a PDF document is done similarly to with PyPDF2. The module to be imported is called fitz and provides a method called `load_page()` for loading a specific page, and for extracting text from a specific page, we can use the `get_text()` method from the page object. The following script allows us to obtain the text for a specific page number. You can find the following code in the `extractTextFromPDF_fitz.py` file in the `pymupdf` folder:

```python
import fitz
pdf_document = "pdf/XMPSpecificationPart3.pdf"
doc = fitz.open(pdf_document)
print ("number of pages: %i" % doc.page_count)
page_number= input("Enter page number:")	
page = doc.load_page(int(page_number)-1)
page_text = page.get_text("text")
print(page_text)
```
This module allows extracting images from PDF files using the get_page_images() method. You can find the following code in the `extractImagesFromPDF_fitz.py` file in the `pymupdf` folder:

```python
import fitz
pdf_document = fitz.open("pdf/XMPSpecificationPart3.pdf")  
for current_page in range(len(pdf_document)):  
    for image in pdf_document.get_page_images(current_page):
        xref = image[0]
        pix = fitz.Pixmap(pdf_document, xref)
        pix.save("page%s-%s.png" % (current_page, xref))
        print("Extracted image page%s-%s.png" % (current_page, xref))
```

The previous script extracts and saves all images that can be found in the PDF document as PNG files. This will be the output when executing the previous script:

```ps
$ python extractImagesromPDF_fitz.py
Extracted image page37-316.png
Extracted image page62-410.png
```
Now that we have reviewed the main modules for extracting metadata from PDF documents, we are going to review the main modules that we can find in Python for extracting the technologies that a website is using.

### Extracting metadata from web browsers

__Wappalyzer__

A tool for uncovering this kind of information is Wappalyzer. Wappalyzer has a database of web application signatures that allows you to identify more than 900 web technologies from more than 50 categories. The tool analyzes multiple elements of a website to determine its technologies using the following HTML elements:

- HTTP response headers on the server
- Meta HTML tags
- JavaScript files, both separately and embedded in the HTML
- Specific HTML content
- HTML-specific comments

python-Wappalyzer ([https://github.com/chorsley/python-Wappalyzer](https://github.com/chorsley/python-Wappalyzer)) is a Python interface for obtaining this information. You can install it with the following command:
```ps
$ pip install python-Wappalyzer
```
We could use this module to obtain information about technologies used in the frontend and backend layers of a website:
```python
>>> from Wappalyzer import Wappalyzer, WebPage
>>> wappalyzer = Wappalyzer.latest()
>>> webpage = WebPage.new_from_url('http://www.python.org')
>>> wappalyzer.analyze(webpage)
{'Varnish', 'jQuery UI', 'jQuery', 'Nginx', 'Modernizr'}
>>> webpage = WebPage.new_from_url('http://www.packtpub.com')
>>> wappalyzer.analyze(webpage)
{'Google Font API', 'jQuery', 'Bootstrap', 'Google Tag Manager', 'Cloudflare'}
>>> wappalyzer.analyze_with_categories(webpage)
{'Google Font API': {'categories': ['Font scripts']}, 'jQuery': {'categories': ['JavaScript libraries']}, 'Bootstrap': {'categories': ['UI frameworks']}, 'Google Tag Manager': {'categories': ['Tag managers']}, 'Cloudflare': {'categories': ['CDN']}}
```

__Firefox forensics with Python__

Firefox stores browser data in SQLite databases whose location depends on the operating system. For example, in the Linux operating system, this data is located at `/home/<user>/.mozilla/Firefox/`.

For example, in the `places.sqlite` file, we can find the database that contains the browsing history, and it can be examined using any SQLite browser. We can see the SQLite browser with the tables available in the `places.sqlite` database.

We could build a Python script that extracts information from the `moz_downloads, moz_cookies, and moz_historyvisits` tables. We are getting downloads from the moz_downloads table, and for each result, we print information about the filename and the download date. You can find the following code in the `firefoxParseProfile.py` file inside the `firefox_profile` folder:
```python
import sqlite3
import os
def getDownloads(downloadDB):
    try:
        connection = sqlite3.connect(downloadDB)
        cursor = connection.cursor()
        cursor.execute('SELECT name, source, datetime(endTime/1000000,\'unixepoch\') FROM moz_downloads;')
        print('\n[*] --- Files Downloaded --- ')
        for row in cursor:
            print('[+] File: ' + str(row[0]) + ' from source: ' + str(row[1]) + ' at: ' + str(row[2]))
    except Exception as exception:
        print('\n[*] Error reading moz_downloads database ',exception)
```
In the following code, we are getting cookies from the `moz_cookies` table, and for each result, we print information about the host and the cookie name and value:
```python
def getCookies(cookiesDB):
    try:
        connection = sqlite3.connect(cookiesDB)
        cursor = connection.cursor()
        cursor.execute('SELECT host, name, value FROM moz_cookies')
        print('\n[*] -- Found Cookies --')
        for row in cursor:
            print('[+] Host: ' + str(row[0]) + ', Cookie: ' + str(row[1]) + ', Value: ' + str(row[2]))
    except Exception as exception:
        print('\n[*] Error reading moz_cookies database ',exception)
```

In the following code, we are getting the history from the `moz_places` and `moz_historyvisits` tables, and for each result, we print information about the date and site visited:
```python
def getHistory(placesDB):
    try:
        connection = sqlite3.connect(placesDB)
        cursor = connection.cursor()
        cursor.execute("select url, datetime(visit_date/1000000, 'unixepoch') from moz_places, moz_historyvisits where visit_count > 0 and moz_places.id== moz_historyvisits.place_id;")
        print('\n[*] -- Found History --')
        for row in cursor:
            print('[+] ' + str(row[1]) + ' - Visited: ' + str(row[0]))
    except Exception as exception:
        print('\n[*] Error reading moz_places,moz_historyvisits databases ',exception)
```
In our main program, we make the calls to the previously defined functions, passing as a parameter the corresponding SQLite database file for each one.

```python
def main():
    if os.path.isfile('downloads.sqlite'):
        getDownloads('downloads.sqlite')
    else:
        print('[!] downloads.sqlite not found ')
    if os.path.isfile('cookies.sqlite'):
        getCookies('cookies.sqlite')
    else:
        print('[!] cookies.sqlite not found ')
    if os.path.isfile('places.sqlite'):
        getHistory('places.sqlite')
    else:
        print('[!] places.sqlite not found: ')
if __name__ == '__main__':
    main()
```
Now that we have reviewed the main files where the downloads, cookies, and stored history of the Firefox browser are located, we are going to review the module firefox-profile ([https://pypi.org/project/firefox-profile](https://pypi.org/project/firefox-profile)), which automates the process of extracting Firefox profile metadata.

```ps
$ pip install firefox-profile
```
We can build a Python script that extracts information from the Firefox profiles. You can find the following code in the `get_firefox_profiles.py` file inside the `firefox_profile` folder:
```python
from firefox_profile import FirefoxProfile
for profile in FirefoxProfile.get_profiles():
    recovery_data = profile.get_recovery_data()
    if recovery_data is None:
        continue
    for i, window in enumerate(recovery_data.windows):
        print(f"window {i}")
        print(f"  workspace: {window.workspace}")
        print(f"  zindex: {window.zindex}")
        print(f"  size: {window.size!r}")
        print(f"  position: {window.position!r}")
        print(f"  mode: {window.mode}")
        print(f"  tabs:")
        for j, tab in enumerate(window.tabs):
            print(f"    tab {j}")
            print(f"      url: {tab.url}")
            print(f"      title: {tab.title}")
            print(f"      last_accessed: {tab.last_accessed}")
```
With the execution of the previous script, we can obtain those URLs the user has used in the navigation with their Firefox profile