import sys
import requests
from bs4 import BeautifulSoup



if len(sys.argv) != 2:
    print("Usage: python script.py <URL>")
    sys.exit(1)

url = sys.argv[1]

data= requests.get(url)
soup=BeautifulSoup(data.text,'html.parser')

if soup.title:
    title = soup.title.get_text().strip()
    print(title)
else:
    print("No title found in the HTML document.")

#now extract the body text
print("\nBody Text:")
b=soup.get_text(separator="\n", strip=True)
print(b)

print("\nLinks:")
links = soup.find_all('a')
for link in links:
    url = link.get("href")
    print(url)

