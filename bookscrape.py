import requests
from bs4 import BeautifulSoup
import pandas as pd
titles=[]
prices=[]
for i in range(1,25):
    url="https://books.toscrape.com/catalogue/page-"+str(i)+".html"
    r=requests.get(url)

    if r.status_code != 200:
        print(f"Failed to fetch page {i}")
        continue
    # print(r.status_code)
    soup=BeautifulSoup(r.content,"html.parser")
    title=soup.find_all("h3")
    for name in title:
        n=name.text
        titles.append(n)
    # print(titles)
    price=soup.find_all("p",class_="price_color")
    for p in price:
        pr=p.text.replace("£","")
        prices.append(pr)
    # print(prices)
df=pd.DataFrame({"title":titles,"price":prices})
print(df)
df.to_csv("books1.csv",index=False)

