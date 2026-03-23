import pandas as pd
from dotenv import load_dotenv
import config


load_dotenv()


print(config.CLIENT_SERP_API)

query = []
ids = []
values = []

for  word in config.KEYWORDS:

    result_of_search_rising = config.CLIENT_SERP_API.search({
        'engine':'google_trends',
        'q':word,
        'geo':'',
        'data_type':'RELATED_QUERIES'
    })

    if 'related_queries' not in result_of_search_rising:
        print("No related queries for:", word)
        continue

    result = result_of_search_rising['related_queries']['top']

   

    for i, items in enumerate(result):

        query.append(items['query'])
        ids.append(i)
        values.append(items['extracted_value'])
        if i == 5:
            break


df = pd.DataFrame({
        'id':ids,
        'queries': query,
        'value': values
        })

   
df.to_csv('data/raw/result_google_alternatives.csv', index=False)
   











    # print(result['rising'])
    # break