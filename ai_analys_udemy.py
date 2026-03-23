import google.generativeai as genai
import config
import pandas as pd

genai.configure(api_key=config.GOOGLE_AI_API)

model = genai.GenerativeModel('gemini-3-flash-preview')

df = pd.read_csv('data/raw/udemy_comments.csv')
comments_list = df['comment'].to_list()

coments = '\n'.join(
    f'comment {i+1} : {c}' for i, c in enumerate(comments_list)
)

prompt = f"""
You are a product researcher.

Below are customer comments about IELTS preparation.

Read all comments carefully.

Find:

- main pain points
- customer needs
- missing features
- common complaints
- opportunities for product

Write short, practical business analysis.

Comments list:

{coments}
"""

response = model.generate_content(prompt)

result = response.text

import os

os.makedirs('data/ai_analys', exist_ok=True)
with open('data/ai_analys/ai_analys_udemy.txt', 'w', encoding='utf-8') as f:
    f.write(result)