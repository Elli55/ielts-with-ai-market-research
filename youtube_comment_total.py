import pandas as pd
import config
from googleapiclient.discovery import build

youtube = build(
    'youtube',
    'v3',
    developerKey=config.YOUTUBE_API
)



df = pd.read_csv('data/raw/youtube_related_video_statistics.csv')
video_ids = df['videoIds'].to_list()

videoId = []
comment = []

for idd in video_ids:
    result = youtube.commentThreads().list(
        part='snippet',
        videoId= idd,
        maxResults = 100,
        textFormat = 'plainText'
    ).execute()

    for item in result['items']:

        snipped = item['snippet']['topLevelComment']['snippet']

        videoId.append(snipped['videoId'])
        comment.append(snipped['textOriginal'])
        

df_youtube_total_comments = pd.DataFrame({
    'videoId':videoId,
    'comment':comment
})

df_youtube_total_comments.to_csv('data/raw/comment_total_youtube.csv')