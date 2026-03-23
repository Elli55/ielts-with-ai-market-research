# IELTS Market Research — AI-Assisted Analysis Pipeline

This project was built for a real client. The goal was simple: **is there enough market demand to launch an AI-based IELTS preparation course?**

To answer that, data was collected from three different sources, cleaned, and analyzed using Google's AI model. The entire process was automated with Python.



## What Was Done?

### 1. Google Trends — Mapping Search Demand
Google Trends was queried through SerpAPI in two directions:

- **Time series:** Search volume for keywords like "IELTS preparation", "AI for IELTS", and "IELTS writing with AI" over the last 12 months. The goal was to understand seasonality and identify when AI entered the IELTS space at scale.
- **Related queries:** Other keywords Google's algorithm associates with the same audience. The goal was to map the full interest profile of potential buyers.

### 2. YouTube — Competitor Landscape and Audience Behavior
The YouTube Data API v3 was used to pull the most visible videos for target keywords. For each video, view count, like count, and comment count were collected.

Two separate comment datasets were then built:
- **All comments:** Up to 100 comments per video — to understand general sentiment and pain points.
- **AI-filtered comments:** Only comments mentioning "AI", "ChatGPT", "Gemini", etc. — to understand how the audience already thinks about and uses AI tools.

Over 2,500 real user comments were collected in total.

### 3. Udemy — What Paying Students Actually Think
Two groups were selected from existing IELTS courses on Udemy: the 50 highest-rated reviews and the 50 lowest-rated reviews. The goal was not to get an average picture — it was to see clearly what works and what fails in the current market.

### 4. Gemini API — Analyzing 3,000+ Comments at Scale
Reading 3,000+ comments one by one and turning them into business insights is not realistic for one person. Google Gemini (via AI Studio API) processed the comments in batches of 200. Each batch was analyzed independently, then all results were passed through a second prompt to produce one final business report.

The key advantage of this approach: the first comment and the last comment received the same level of analytical attention.




## Tools Used

| Tool | Purpose |
|------|---------|
| **SerpAPI** | Pulling Google Trends data |
| **YouTube Data API v3** | Video statistics and comment collection |
| **Google Gemini API** | Large-scale text analysis |
| **pandas** | Data cleaning and processing |
| **python-dotenv** | Secure API key management |



## Note

This project was built for a real client engagement. Client details have been anonymized. The code is shared here for portfolio purposes.