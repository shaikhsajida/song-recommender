from googleapiclient.discovery import build

API_KEY = "AIzaSyDarpmhA8gKRkAmkEfbQM4XoY_f07GeKbA"  # paste your key

youtube = build('youtube', 'v3', developerKey=API_KEY)

def search_youtube(query):
    request = youtube.search().list(
        q=query,
        part='snippet',
        type='video',
        maxResults=3
    )
    response = request.execute()
    
    for item in response['items']:
        print("🎵", item['snippet']['title'])
        print("🔗", f"https://www.youtube.com/watch?v={item['id']['videoId']}")
        print("---")

# Test with a query
search_youtube("happy hindi songs")
