import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for image URL
    image_url = input("Enter the image URL: ").strip()

    # Create directory using os.makedirs with exist_ok=True
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image using requests
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL or generate one
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)
        if not filename or '.' not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"  # Generate unique name

        # Save image in binary mode
        file_path = os.path.join(save_dir, filename)
        with open(file_path, "wb") as file:
            file.write(response.content)

        print(f"✅ Image saved successfully as: {file_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet or the URL.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Try again later.")
    except requests.exceptions.RequestException as err:
        print(f"❌ An error occurred: {err}")

if __name__ == "__main__":
    fetch_image()