from googleapiclient.discovery import build
import config
import pandas as pd

youtube = build(
    'youtube',
    'v3',
    developerKey=config.YOUTUBE_API
)


title = []
chanel_title = []
view_count = []
like_count = []
comment_count = []
urls = []
idss = []


for word in config.KEYWORDS:

    ids = []
    
    result =youtube.search().list(
        part='snippet',
        q=word,
        type='video',
        maxResults = 5
    ).execute()

    for item in result['items']:
        ids.append(item['id']['videoId'])
        idss.append(item['id']['videoId'])
        title.append(item['snippet']['title'])
        chanel_title.append(item['snippet']['channelTitle'])

    for id in ids:
        url = f"https://www.youtube.com/watch?v={id}"
        urls.append(url)
        result = youtube.videos().list(
            part='statistics',
            id=id

        ).execute()
        
        for item in result['items']:

            view_count.append(item['statistics'].get('viewCount',0 ))
            like_count.append(item['statistics'].get('likeCount', 0))
            comment_count.append(item['statistics'].get('commentCount', 0))

df = pd.DataFrame({
    
    'title': title,
    'chanelTitle':chanel_title,
    'viewCount':view_count,
    'likeCount':like_count,
    'commentCount':comment_count,
    'url':urls,
    'videoIds':idss



})

df.to_csv('data/raw/youtube_related_video_statistics.csv')


