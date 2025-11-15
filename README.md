# Supadata Transcript Downloader

Downloads transcripts from social media URLs using the Supadata API.

## Setup

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install supadata python-dotenv
Create a .env file in the project root:
cp .env.example .env
Add your Supadata API key to .env:
SUPADATA_API_KEY=your_actual_api_key_here
Create a links.txt file with URLs (one per line)Usage
python transcript_downloader.py
Transcripts will be saved in the transcripts/ folder.
Files
transcript_downloader.py - Main script
links.txt - Input file with URLs
.env - Your API key (not tracked by git)
transcripts/ - Output folder (not tracked by git)