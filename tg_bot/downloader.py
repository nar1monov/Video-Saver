import os
from yt_dlp import YoutubeDL
from pathlib import Path
from config import YTDLP_OPTS, AUDIO_OPTS


def download_video(url: str):
    with YoutubeDL(YTDLP_OPTS) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
    return os.path.abspath(filename)


def download_audio(url: str):
    with YoutubeDL(AUDIO_OPTS) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
    mp3 = Path(filename).with_suffix(".mp3")
    return os.path.abspath(mp3)
