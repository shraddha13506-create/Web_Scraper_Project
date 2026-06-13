#web scraper basic
import requests
from bs4 import BeautifulSoup

url=input("Enter the webpage url: ")
header={ "User-Agent" : "Mozilla/5.0" }
page=requests.get(url, headers=header)
soup=BeautifulSoup(page.text, "html.parser")

print("1. title\n 2.Pargraph\n 3.Links\n 4.Image 5.HTML code")
ch = input("Choose:")


if ch == '1': 
    print(soup.title.text)
elif ch == '2':
    for para in soup.find_all("p"):
      print(para.text)
elif ch == '3':
    links = soup.find_all("a")
    for link in links[:10]:
      print(link.get("href"))
elif ch == '4':
    images = soup.find_all("img")

    for image in images:
        print(image.get("src"))
else :
    print(soup)
  
