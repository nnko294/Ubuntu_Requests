import requests
import os
import hashlib
from urllib.parse import urlparse
from datetime import datetime

# 🌍 Ubuntu Greeting
def greet():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

# 📁 Create directory
def create_directory(path="Fetched_Images"):
    os.makedirs(path, exist_ok=True)
    return path

# 🧠 Generate filename from URL or fallback
def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else f"image_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"

# 🔐 Generate hash to detect duplicates
def generate_file_hash(content):
    return hashlib.md5(content).hexdigest()

# 🧠 Check headers for content type and length
def is_valid_image(response):
    content_type = response.headers.get("Content-Type", "")
    return "image" in content_type.lower()

# 🛡️ Download image with precautions
def download_image(url, directory, downloaded_hashes):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        if not is_valid_image(response):
            print(f"✗ Skipped (not an image): {url}")
            return

        file_hash = generate_file_hash(response.content)
        if file_hash in downloaded_hashes:
            print(f"✗ Duplicate image skipped: {url}")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)

        with open(filepath, 'wb') as f:
            f.write(response.content)

        downloaded_hashes.add(file_hash)
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

# 🧩 Main logic
def main():
    greet()
    directory = create_directory()
    downloaded_hashes = set()

    urls = input("Please enter image URLs (comma-separated): ").split(',')

    for url in map(str.strip, urls):
        if url:
            download_image(url, directory, downloaded_hashes)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()