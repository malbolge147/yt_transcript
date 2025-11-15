#!/data/data/com.termux/files/usr/bin/env python3
import os
import re

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (NoTranscriptFound,
                                            TranscriptsDisabled)

input_file = 'links.txt'
output_folder = 'transcripts'
os.makedirs(output_folder, exist_ok=True)


def extract_video_id(url):
    # Remove any trailing garbage
    url = url.strip()

    match = re.search(r'youtu\.be/([A-Za-z0-9_-]{11})', url)
    if match:
        return match.group(1)
    match = re.search(r'v=([A-Za-z0-9_-]{11})', url)
    if match:
        return match.group(1)
    return None


with open(input_file, encoding='utf-8') as f:
    urls = [line.strip() for line in f if line.strip()]

for i, url in enumerate(urls, start=1):
    video_id = extract_video_id(url)
    if not video_id:
        print(f'❌ Skipping invalid URL: {url}')
        continue

    print(f'🎥 [{i}/{len(urls)}] Processing: {url}')
    try:
        # Changed from fetch() to get_transcript()
        transcript = YouTubeTranscriptApi.get_transcript(
            video_id, languages=['en']
        )
        transcript_text = '\n'.join(
            [item['text'] for item in transcript]
        )

        output_path = os.path.join(
            output_folder, f'video_{i}_{video_id}.txt'
        )
        with open(
            output_path, 'w', encoding='utf-8'
        ) as out:
            out.write(transcript_text)

        print(f'✅ Saved transcript to {output_path}\n')

    except (TranscriptsDisabled, NoTranscriptFound):
        print(f'⚠️ No transcript available for: {url}\n')
    except Exception as e:
        print(
            f'❌ Error fetching transcript for {url}: {e}\n'
        )

print(
    "✅ Done! All available transcripts saved in the 'transcripts' folder."
)
