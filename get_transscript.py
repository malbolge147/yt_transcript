#!/data/data/com.termux/files/usr/bin/env python3
import time
from pathlib import Path
from urllib.parse import urlparse
from dotenv import load_dotenv
from supadata import Supadata, SupadataError
import os

load_dotenv()
# Initialize the client
supadata = Supadata(
    api_key=os.get_getenv("SAPADATA_API_KEY"))

# Create output directory for transcripts
output_dir = Path('transcripts')
output_dir.mkdir(exist_ok=True)


def sanitize_filename(url):
    """Create a safe filename from URL"""
    parsed = urlparse(url)
    # Extract path and remove special characters
    path_parts = parsed.path.strip('/').replace('/', '_')
    domain = parsed.netloc.replace('.', '_')

    # Create filename with domain and path
    if path_parts:
        filename = f'{domain}_{path_parts}.txt'
    else:
        filename = f'{domain}.txt'

    # Remove any remaining problematic characters
    filename = ''.join(
        c
        for c in filename
        if c.isalnum() or c in ('_', '-', '.')
    )
    return filename[:200]  # Limit length


def process_url(url, index):
    """Process a single URL and save transcript"""
    try:
        print(f'\n[{index}] Processing: {url}')

        # Get transcript
        transcript = supadata.transcript(
            url=url.strip(),
            lang='en',
            text=True,
            mode='auto',
        )
        #        print(transcript)
        print(transcript.content)

        # Generate filename
        filename = sanitize_filename(url)
        output_path = output_dir / filename

        # Handle immediate results
        if hasattr(transcript, 'content'):
            with open(
                output_path, 'a', encoding='utf-8'
            ) as f:
                f.write(f'URL: {url}\n')
                f.write(f'Language: {transcript.lang}\n')
                f.write(f'\n{"=" * 80}\n\n')
                f.write(transcript.content)

            print(f'✓ Saved to: {output_path}')
            return True

        # Handle async processing
        else:
            print(
                f'⏳ Async processing started. Job ID: {transcript.job_id}'
            )
            with open(
                output_path, 'w', encoding='utf-8'
            ) as f:
                f.write(f'URL: {url}\n')
                f.write(f'Job ID: {transcript.job_id}\n')
                f.write(
                    'Status: Processing (check later with batch.get_batch_results)\n'
                )

            print(f'ℹ Info saved to: {output_path}')
            return False

    except SupadataError as e:
        error_path = (
            output_dir
            / f'error_{index}_{sanitize_filename(url)}'
        )
        with open(error_path, 'w', encoding='utf-8') as f:
            f.write(f'URL: {url}\n')
            f.write(f'Error: {e!s}\n')
        print(f'✗ Error: {e}')
        return False
    except Exception as e:
        print(f'✗ Unexpected error: {e}')
        return False


def main():
    # Read URLs from links.txt
    try:
        with open('links.txt', encoding='utf-8') as f:
            urls = [
                line.strip()
                for line in f
                if line.strip() and not line.startswith('#')
            ]
    except FileNotFoundError:
        print('Error: links.txt not found!')
        return

    if not urls:
        print('No URLs found in links.txt')
        return

    print(f'Found {len(urls)} URL(s) to process')
    print(f'Output directory: {output_dir.absolute()}')

    # Process each URL
    successful = 0
    for i, url in enumerate(urls, 1):
        if process_url(url, i):
            successful += 1

        # Add delay between requests to avoid rate limiting
        if i < len(urls):
            time.sleep(1)

    print(f'\n{"=" * 80}')
    print('Processing complete!')
    print(f'Successful: {successful}/{len(urls)}')
    print(f"Check the '{output_dir}' folder for results")


if __name__ == '__main__':
    main()
