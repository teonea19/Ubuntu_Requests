import requests
import os
import hashlib
from urllib.parse import urlparse

def safe_filename(url):
    """Generate a safe filename from URL."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  # fallback if URL doesn't have filename
        filename = "downloaded_image.jpg"
    return filename

def file_already_exists(filepath, content):
    """Check if file already exists with same content (prevent duplicates)."""
    if not os.path.exists(filepath):
        return False
    
    # Compare hash of existing file and new content
    with open(filepath, 'rb') as f:
        existing_hash = hashlib.sha256(f.read()).hexdigest()
    new_hash = hashlib.sha256(content).hexdigest()
    return existing_hash == new_hash

def fetch_image(url, save_dir="Fetched_Images"):
    """Fetch a single image from a given URL."""
    try:
        # Make directory if not exists
        os.makedirs(save_dir, exist_ok=True)

        # Fetch image with headers
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0 (Respectful Bot)"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check content type before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (Not an image): {url}")
            return

        # Determine filename
        filename = safe_filename(url)
        filepath = os.path.join(save_dir, filename)

        # Prevent duplicate download
        if os.path.exists(filepath) and file_already_exists(filepath, response.content):
            print(f"✓ Duplicate skipped: {filename}")
            return

        # Save the file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for multiple URLs (comma-separated)
    urls = input("Please enter one or more image URLs (comma-separated): ")
    url_list = [u.strip() for u in urls.split(",") if u.strip()]

    for url in url_list:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
