import base64
import cv2
import numpy as np
from flask import Flask, render_template, request
from deepface import DeepFace
from googleapiclient.discovery import build

app = Flask(__name__)

YOUTUBE_API_KEY = "AIzaSyDarpmhA8gKRkAmkEfbQM4XoY_f07GeKbA"
youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)

def search_youtube(query, max_results=1):
    """Fetch 1 song for detected emotion"""
    request = youtube.search().list(
        q=query,
        part='snippet',
        type='video',
        maxResults=max_results
    )
    response = request.execute()
    item = response['items'][0]
    video_id = item['id']['videoId']
    title = item['snippet']['title']
    return video_id, title

def detect_face_emotion(img):
    """Run DeepFace on captured frame"""
    result = DeepFace.analyze(img, actions=['emotion'], enforce_detection=False)
    return result[0]['dominant_emotion']

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/detect_emotion', methods=['POST'])
def detect_emotion():
    # Get base64 image from form
    image_data = request.form['imageData'].split(",")[1]
    image_bytes = base64.b64decode(image_data)
    np_arr = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    # Detect emotion
    detected_emotion = detect_face_emotion(frame)
    print("Detected Emotion:", detected_emotion)

    # Map emotion to query (simplify to happy/sad/romantic/energetic)
    emotion_map = {
        "happy": "happy songs",
        "sad": "sad songs",
        "angry": "energetic songs",
        "fear": "calm relaxing songs",
        "surprise": "party songs",
        "neutral": "chill songs",
        "disgust": "motivational songs"
    }
    query = emotion_map.get(detected_emotion.lower(), "popular songs")

    # Get YouTube song
    video_id, title = search_youtube(query)

    return render_template("play_song.html", emotion=detected_emotion, video_id=video_id, title=title)

if __name__ == "__main__":
    app.run(debug=True)
