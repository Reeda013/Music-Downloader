from yt_dlp import YoutubeDL
from pathlib import Path

url = input("Enter URL: ")

download_path = Path.home() / "MusicDownloader" / "Music"

options = {"format":"bestaudio/best",
           "outtmpl":str(download_path / "%(title)s.%(ext)s"),
           "postprocessors":[{"key":"FFmpegExtractAudio",
                              "prefferedcodec":"mp3",
                              "prefferedquality":"192"}],}
with YoutubeDL(options) as ydl:
    ydl.download([url])
