#!/data/data/com.termux/files/usr/bin/env python3
"""
YouTube Transcript Downloader using yt-dlp
Reads YouTube URLs from links.txt and saves transcripts to the transcripts/ folder

Install with: pip install yt-dlp
"""

import re
import subprocess
from pathlib import Path


def extract_video_id(url):
    """Extract video ID from various YouTube URL formats"""
    url = url.strip()

    patterns = [
        r'youtu\.be/([a-zA-Z0-9_-]{11})',
        r'youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})',
        r'youtube\.com/embed/([a-zA-Z0-9_-]{11})',
        r'youtube\.com/v/([a-zA-Z0-9_-]{11})',
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    return None


def download_transcript_ytdlp(video_id, output_folder):
    """Download transcript using yt-dlp (both manual and auto-generated)"""
    try:
        url = f'https://www.youtube.com/watch?v={video_id}'
        output_file = output_folder / f'{video_id}.txt'

        # Try to download both manual and auto-generated subtitles
        cmd = [
            'yt-dlp',
            '--skip-download',
            '--write-auto-subs',  # Auto-generated captions
            '--write-subs',  # Manual subtitles
            '--sub-lang',
            'en',
            '--sub-format',
            'vtt',  # VTT format is more reliable
            '--convert-subs',
            'srt',  # Convert to SRT for easier parsing
            '--output',
            str(output_folder / video_id),
            url,
        ]

        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=30
        )

        # Check for subtitle files (try both .en.srt and .en-US.srt patterns)
        possible_files = [
            output_folder / f'{video_id}.en.srt',
            output_folder / f'{video_id}.en-US.srt',
            output_folder / f'{video_id}.en-GB.srt',
        ]

        subtitle_file = None
        for f in possible_files:
            if f.exists():
                subtitle_file = f
                break

        if subtitle_file:
            # Read and clean up the subtitle (remove timestamps)
            with open(subtitle_file, encoding='utf-8') as f:
                lines = f.readlines()

            # Parse SRT format and extract only text
            text_lines = []
            for line in lines:
                line = line.strip()
                # Skip sequence numbers, timestamps, and empty lines
                if (
                    line
                    and not line.isdigit()
                    and '-->' not in line
                ):
                    text_lines.append(line)

            transcript = '\n'.join(text_lines)

            # Write to final output with header
            with open(
                output_file, 'w', encoding='utf-8'
            ) as f:
                f.write(f'Video ID: {video_id}\n')
                f.write(f'URL: {url}\n')
                f.write('=' * 80 + '\n\n')
                f.write(transcript)

            # Remove the temporary subtitle file
            subtitle_file.unlink()

            return True, None
        else:
            return (
                False,
                'No transcripts/subtitles available',
            )

    except subprocess.TimeoutExpired:
        return False, 'Timeout'
    except Exception as e:
        return False, str(e)


def main():
    # Check if yt-dlp is installed
    try:
        subprocess.run(
            ['yt-dlp', '--version'],
            capture_output=True,
            check=True,
        )
    except (
        subprocess.CalledProcessError,
        FileNotFoundError,
    ):
        print('❌ Error: yt-dlp is not installed!')
        print('Install it with: pip install yt-dlp')
        return

    # Setup paths
    input_file = Path('links.txt')
    output_folder = Path('transcripts')
    output_folder.mkdir(exist_ok=True)

    # Check if input file exists
    if not input_file.exists():
        print(f'❌ Error: {input_file} not found!')
        return

    # Read URLs
    with open(input_file, encoding='utf-8') as f:
        urls = [line.strip() for line in f if line.strip()]

    if not urls:
        print('❌ No URLs found in links.txt')
        return

    print(f'📋 Found {len(urls)} URLs to process\n')

    # Process each URL
    successful = 0
    failed = 0

    for i, url in enumerate(urls, 1):
        # Extract video ID
        video_id = extract_video_id(url)

        if not video_id:
            print(
                f'[{i}/{len(urls)}] ❌ Invalid URL: {url}\n'
            )
            failed += 1
            continue

        print(
            f'[{i}/{len(urls)}] 🎥 Processing: {video_id}'
        )

        # Download transcript
        success, error = download_transcript_ytdlp(
            video_id, output_folder
        )

        if success:
            print(
                f'    ✅ Saved to transcripts/{video_id}.txt\n'
            )
            successful += 1
        else:
            print(f'    ❌ Failed: {error}\n')
            failed += 1

    # Summary
    print('=' * 80)
    print(
        f'✅ Complete! {successful} successful, {failed} failed'
    )
    print(
        f'📁 Transcripts saved in: {output_folder.absolute()}'
    )


if __name__ == '__main__':
    main()
