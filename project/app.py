import pandas as pd

df=pd.read_csv("./project/data/data.csv")
df.info()

#  1. 가격 데이터 전처리
#     가. 쉼표(,) 제거 및 "원" 문자열 제거
#     다. 숫자형(int) 변환, 예시: "18,500원" → 18500
#    2. 출판년월 데이터 전처리
#     가. 연도(year) 컬럼 추출
#     나. 월(month) 컬럼 추출,

df['가격']=df['가격'].str.replace({",":"","원":""})
df['가격']=df['가격'].astype(int)

df['출판년월']=pd.to_datetime(df['출판년월'], format='%Y년 %m월')
df['연도']=df['출판년월'].dt.year
df['월']=df['출판년월'].dt.month

# 3. 기본 통계 분석 기능
#   1. 가격 통계 분석
#     가. 평균 가격 계산
#     나. 최고 가격 계산
#     다. 최저 가격 계산
#   2. 출판년도 분석
#     가. 연도별 도서 수 계산

pricemean=(df['가격'].mean())
pricemax=((df['가격'].max()))
pricemin=((df['가격'].min()))

df["연도별"]=df['연도'].dt.year
print(df)