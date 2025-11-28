import os

OUTPUT_DIR = "downloads"
os.makedirs(OUTPUT_DIR, exist_ok=True)

YTDLP_OPTS = {
    'outtmpl': f'{OUTPUT_DIR}/%(title)s.%(ext)s',
    'format': 'mp4',
    'quiet': True,
}

AUDIO_OPTS = {
    'outtmpl': f'{OUTPUT_DIR}/%(title)s.%(ext)s',
    'format': 'bestaudio/best',
    'quiet': True,
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
    }],
}
