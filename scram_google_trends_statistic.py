import serpapi as sp
from dotenv import load_dotenv
import os
import json
import config
import csv
from datetime import datetime as dt
import pandas as pd


load_dotenv()
os.makedirs('data/raw', exist_ok=True)



print('google trendslə əlaqəni qurdoxx \n --------\n')

ids = []
dates= []
rows = {}

for word in config.KEYWORDS:



    result_google_trends = config.CLIENT_SERP_API.search({
        'engine': 'google_trends',
        'q': word,
        'date':'today 12-m',
        'hl':'en',
        "data_type":"TIMESERIES",
        'geo':''
    })

    print(f'"{word}" keywordü üçün googleda axtarış statistikasl çəkildi\n --------\n')


    result_timed = result_google_trends['interest_over_time']['timeline_data']
    i = 0

    values = []
    for item in result_timed:
            
        date_stamb = int(item['timestamp'])
        clean_date = dt.fromtimestamp(date_stamb).strftime('%Y-%m-%d')
        if len(dates)< len(result_timed):

            dates.append(clean_date)
            ids.append(i)
            i += 1

        value = item['values'][0]['value']
        values.append(value)
    
    rows[word] = values




   

        

df = pd.DataFrame(rows)

df.insert(0, 'date',dates)
df.insert(0, 'id', ids)

df.to_csv('data/raw/result_google_trends.csv')


