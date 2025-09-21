import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL(s) from user (allow multiple, separated by spaces)
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        try:
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise exception for bad status codes

            # Check headers for safety
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            if not filename:
                filename = "downloaded_image.jpg"

            # Prevent duplicates (hash content to check uniqueness)
            file_hash = hashlib.md5(response.content).hexdigest()
            filepath = os.path.join("Fetched_Images", filename)

            if os.path.exists(filepath):
                with open(filepath, "rb") as existing_file:
                    existing_hash = hashlib.md5(existing_file.read()).hexdigest()
                    if file_hash == existing_hash:
                        print(f"✗ Duplicate skipped: {filename}")
                        continue
                    else:
                        # Add hash to filename to avoid overwriting
                        name, ext = os.path.splitext(filename)
                        filename = f"{name}_{file_hash[:6]}{ext}"
                        filepath = os.path.join("Fetched_Images", filename)

            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}\n")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
