import requests
import re
import json
import subprocess
import whisper
import os

# -------------------------------
# 1. Fetch first YouTube video
# -------------------------------
class YouTubeSearchAgent:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept-Language": "en-US,en;q=0.9",
        }

    def get_first_video_link(self, query):
        query = query.replace(" ", "+")
        url = f"https://www.youtube.com/results?search_query=how to make lazannia"

        response = requests.get(url, headers=self.headers)
        html = response.text

        match = re.search(r"var ytInitialData = (.*?);</script>", html)
        if not match:
            return None

        data = json.loads(match.group(1))

        contents = data["contents"]["twoColumnSearchResultsRenderer"][
            "primaryContents"]["sectionListRenderer"]["contents"]

        for section in contents:
            items = section.get("itemSectionRenderer", {}).get("contents", [])
            for item in items:
                if "videoRenderer" in item:
                    video_id = item["videoRenderer"]["videoId"]
                    return f"https://www.youtube.com/watch?v={video_id}"

        return None


# -------------------------------
# 2. Download audio using yt-dlp
# -------------------------------
def download_audio(video_url):
    command = [
        "yt-dlp",
        "-f", "bestaudio",
        "--extract-audio",
        "--audio-format", "mp3",
        "--hls-use-mpegts",
        "-o", "audio.%(ext)s",
        video_url
    ]
    subprocess.run(command, check=True)


# -------------------------------
# 3. Transcribe using Whisper
# -------------------------------
def transcribe_mp3_to_txt(mp3_path, output_txt):
    model = whisper.load_model("base")
    result = model.transcribe(mp3_path)

    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(result["text"])

    print("Transcription saved to:", output_txt)


# -------------------------------
# 4. Run full pipeline
# -------------------------------
if __name__ == "__main__":
    query = "how to make lasagna"   # <-- dish name comes here

    agent = YouTubeSearchAgent()
    video_link = agent.get_first_video_link(query)

    if not video_link:
        print("No video found")
        exit()

    print("Video link:", video_link)

    download_audio(video_link)

    if not os.path.exists("audio.mp3"):
        print("Audio download failed")
        exit()

    transcribe_mp3_to_txt("audio.mp3", "transcription.txt")
