import pandas as pd


df_total = pd.read_csv('data/raw/ne_udemy_comments.csv')

df_total = df_total.dropna(subset=['comment'])

print(f"boslar silindi {len(df_total)}")

import re

def clean_df(x):

    x = str(x).strip()

    if len(x) < 10:
        return None

    if re.fullmatch(r'[^\w\s]+', x):
        return None

    return x


df_total['comment'] = df_total['comment'].apply(clean_df)

df_total = df_total.dropna(subset=['comment'])

print(f"emoji getdi {len(df_total)}")



comments_list = df_total['comment'].to_list()

import google.generativeai as genai
import config

genai.configure(api_key=config.GOOGLE_AI_API)

model = genai.GenerativeModel('gemini-3-flash-preview')



open('data/ai_analys/ne_result_of_bratchs.txt', 'w').close()


for i in range(0, len(comments_list), 200):

    batch = comments_list[i:i+200]

    text = '\n'.join(
        f'comment{j+1}: {c}' for j, c in enumerate(batch)
    )

    prompt = f"""
You are a product researcher.

Below are customer comments about IELTS preparation from Udemy.

Read all comments carefully.

Find:

- main pain points
- customer needs
- missing features
- common complaints
- opportunities for product



Comments list:

{text}
"""

    result = model.generate_content(prompt)

    with open('data/ai_analys/ne_result_of_bratchs.txt', 'a', encoding='utf-8') as f:
        f.write(result.text + "\n\n")

    print("batch done")




with open('data/ai_analys/ne_result_of_bratchs.txt', 'r', encoding='utf-8') as f:

    text = f.read()

final_prompt = f"""
These are partial analyses of user comments about IELTS preparation from Udemy.

Create ONE FINAL business report.

Find:
- main pain points
- customer needs
- missing features
- common complaints
- opportunities for product


{text}
"""

final_result = model.generate_content(final_prompt)


with open('data/ai_analys/ne_final_of_brachs.txt', 'w', encoding='utf-8') as f:
    f.write(final_result.text)