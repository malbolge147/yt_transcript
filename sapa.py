#!/data/data/com.termux/files/usr/bin/env python3
from supadata import Supadata
import os
try:
    API_KEY=os.environ(SUPADATA_API_KEY)
except:
    with open(".env","r",encoding="utf-8") as f:
        API_KEY=f.read().strip()
# Initialize the client
supadata = Supadata(api_key=API_KEY)
    'sd_87a9ae8ae4c4b1631c9a6b06cc83ad30'


# Get transcript from any supported platform (YouTube, TikTok, Instagram, X (Twitter), file URLs)
transcript = supadata.transcript(
    url='https://x.com/SpaceX/status/1481651037291225113',
    lang='en',  # Optional: preferred language
    text=True,  # Optional: return plain text instead of timestamped chunks
    mode='auto',  # Optional: "native", "auto", or "generate"
)

# For immediate results
if hasattr(transcript, 'content'):
    print(f'Transcript: {transcript.content}')
    print(f'Language: {transcript.lang}')
else:
    # For async processing (large files)
    print(
        f'Processing started with job ID: {transcript.job_id}'
    )
    # Poll for results using existing batch.get_batch_results method
