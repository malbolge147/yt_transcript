#!/data/data/com.termux/files/usr/bin/env python3
from youtube_transcript_api import YouTubeTranscriptApi

video_id = 'dQw4w9WgXcQ'


def main():
    # Try different methods

    result = YouTubeTranscriptApi.get_transcript(video_id)
    print('get_transcript works!')

    result = YouTubeTranscriptApi.fetch(video_id, ['en'])
    print('fetch works!')


main()

try:
    api = YouTubeTranscriptApi()
    result = api.get_transcript(video_id)
    print('instance method works!')
except:
    pass
