import serpapi as sp
import os
from dotenv import load_dotenv
load_dotenv()

CLIENT_SERP_API =sp.Client(api_key=os.getenv('SERP_API'))
YOUTUBE_API = os.getenv('YOUTUBE_API_KEY')
GOOGLE_AI_API = os.getenv('GEMINI_API_KEY')

KEYWORDS = [
    'IELTS preparation',     
    'IELTS writing with AI',          
    'IELTS reading with AI',          
    'AI for IELTS',           
    'IELTS online course'
]



AI_KEWORDS = [
    'chat gpt',
    'chatgpt',
    'AI',
    'gemini',
    'claude',
    'A.I.'
]