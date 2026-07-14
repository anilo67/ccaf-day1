import ssl
import urllib.request
from html.parser import HTMLParser

class TitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.title = None

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title and self.title is None:
            self.title = data.strip()

url = "https://whitesparkles.com"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
ctx = ssl._create_unverified_context()
with urllib.request.urlopen(req, context=ctx) as response:
    status = response.status
    html = response.read().decode("utf-8", errors="replace")

parser = TitleParser()
parser.feed(html)

print(f"Status code: {status}")
print(f"Page title:  {parser.title}")
