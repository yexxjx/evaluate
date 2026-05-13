import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib as mpl
mpl.rc('font', family='Malgun Gothic')
mpl.rcParams['axes.unicode_minus'] = False
print(mpl.__version__)

df=pd.read_csv("./project/data/data.csv")
df.info()

# 2. 데이터 전처리 기능
#   1. 가격 데이터 전처리
#     가. 쉼표(,) 제거 및 "원" 문자열 제거
#     다. 숫자형(int) 변환, 예시: "18,500원" → 18500
df['가격'] = df['가격'].str.replace(',', '')
df['가격'] = df['가격'].str.replace('원', '')
df['가격']=df['가격'].astype(int)
print(df['가격'])

#    2. 출판년월 데이터 전처리
#     가. 연도(year) 컬럼 추출
#     나. 월(month) 컬럼 추출,
df['출판년월']=pd.to_datetime(df['출판년월'], format='%Y년 %m월')
df['연도']=df['출판년월'].dt.year
df['월']=df['출판년월'].dt.month
print(df['연도'])
print(df['월'])

# 3. 기본 통계 분석 기능
#   1. 가격 통계 분석
#     가. 평균 가격 계산
#     나. 최고 가격 계산
#     다. 최저 가격 계산
pricemean=(df['가격'].mean())
pricemax=((df['가격'].max()))
pricemin=((df['가격'].min()))

print(pricemean, pricemax, pricemin)

#   2. 출판년도 분석
#     가. 연도별 도서 수 계산
year_book=df['연도'].value_counts().sort_index()
print(year_book)

# 4. 데이터 시각화 기능
#   1. 가격 분포 시각화
#     가. 히스토그램 구현
data=df['가격']
plt.hist(data, bins=10)

#     나. 가격대별 도서 개수 출력

#     다. 그래프 제목 및 축 이름 출력
plt.title("가격 분포 시각화")
plt.xlabel("가격대")
plt.ylabel("도서 수")
plt.show()

#   2. 출판년도별 도서 수 시각화
#     가. 막대그래프 구현
#     나. 연도별 출판 도서 수 출력
#     다. 그래프 제목 및 축 이름 출력
plt.bar(year_book.index.astype(str), year_book.values)
plt.title("출판년도별 도서 수 시각화")
plt.xlabel("출판년도")
plt.ylabel("도서 수")
plt.show()