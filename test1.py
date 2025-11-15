#!/data/data/com.termux/files/usr/bin/env python3

from supadata import Supadata, SupadataError
import os
from pathlib import Path
from urllib.parse import urlparse
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize the client with API key from environment
supadata = Supadata(api_key=os.getenv("SUPADATA_API_KEY"))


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
