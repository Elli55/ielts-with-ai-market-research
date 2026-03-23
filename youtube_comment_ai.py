import os 
import pandas as pd
from googleapiclient.discovery import build
import config

youtube = build(
    'youtube',
    'v3',
    developerKey=config.YOUTUBE_API
)


df = pd.read_csv('data/raw/youtube_related_video_statistics.csv')
#df_filtered = df[df['title'].str.contains('|'.join(config.AI_KEWORDS), case=False, na=False)]
video_ids = df['videoIds'].to_list()

videoId = []
comments = []

for idd in video_ids:

    result = youtube.commentThreads().list(
        part='snippet',
        videoId=idd,
        maxResults = 50,
        textFormat = 'plainText',
        searchTerms='ai'  
        
    ).execute()

    for item in result['items']:
        snipped = item['snippet']['topLevelComment']['snippet']
        videoId.append(snipped['videoId'])
        comments.append(snipped['textOriginal'])
        

   
df_ai_comments = pd.DataFrame({
    'videoId':videoId,
    'comment':comments

})

df_ai_comments.to_csv('data/raw/commet_included_ai.csv')