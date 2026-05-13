import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

book_list=[]
for page in range(1,10):
    url=f"https://www.yes24.com/product/category/bestseller?categoryNumber=001&pageNumber={page}&pageSize=120"
    response=requests.get(url)
    soup=BeautifulSoup(response.text,"html.parser")
    books=soup.select("#yesBestList>li")

    for book in books:
        gd_name=book.select_one(".gd_name").get_text().strip()
        info_price=book.select_one(".yes_b").get_text().strip()
        saleNum=book.select_one(".saleNum").get_text().strip()
        info_date=book.select_one(".info_date").get_text().strip()
        book_list.append({"제목":gd_name, "가격":info_price, "판매지수":saleNum, "출판년월":info_date})
    time.sleep(2)
df=pd.DataFrame(book_list)
print(f"{len(df)}개 데이터 수집")

df.to_csv("./project/data/data.csv",index=False, encoding="utf-8",header=True)