import requests
import os
from urllib.parse import urlparse
from datetime import datetime

def download_image(url):
    try:
        # Send GET request to the URL
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Create Fetched_Images directory if it doesn't exist
        os.makedirs('Fetched_Images', exist_ok=True)

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, generate one
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"image_{timestamp}.jpg"

        # Ensure the filename has an extension (assume jpg if not present)
        if not os.path.splitext(filename)[1]:
            filename += '.jpg'

        # Full path to save the image
        filepath = os.path.join('Fetched_Images', filename)

        # Save the image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"Image downloaded successfully and saved as: {filepath}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Connection error occurred. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
    except requests.exceptions.RequestException as req_err:
        print(f"An error occurred: {req_err}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Prompt user for URL
    url = input("Enter the URL of the image to download: ")
    download_image(url)
