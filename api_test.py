# import requests
# import json
# from dotenv import load_dotenv
# import os

# # Load the .env file
# load_dotenv()

# # Get the API key from the environment variables
# api_key = os.getenv("RECRAFT_API_KEY")

# # Set up the API endpoint
# api_url = "https://external.api.recraft.ai/v1/images/generations"  # Replace with the actual API endpoint

# # Formulate the request data
# data = {
#     "prompt": "race car on a track",
#     "style": "vector_illustration",
#     "substyle": "cartoon",
#     "size": "1024x1024",
#     "model":"recraft20b",
#     "controls": {
#         "colors": [
#             {"rgb": [255, 0, 0]},  # Red
#             {"rgb": [0, 255, 0]},  # Green
#         ],
#         "background_color": {"rgb": [0, 0, 0]}  # Black
#     },
#     "response_format": "url"  # This will return a URL for the generated image
# }

# # Headers for the API request, including your API key for authentication
# headers = {
#     "Authorization": f"Bearer {api_key}",
#     "Content-Type": "application/json"
# }

# # Send the POST request to the API
# response = requests.post(api_url, headers=headers, data=json.dumps(data))

# # Check the response status and print the result
# if response.status_code == 200:
#     response_data = response.json()
#     image_url = response_data["data"][0]["url"]
#     print(f"Generated image URL: {image_url}")
# else:
#     print(f"Failed to generate image. Status code: {response.status_code}, Error: {response.text}")


import requests
from dotenv import load_dotenv
import os

# Load the .env file
load_dotenv()

# Get the API key from the environment variables
api_key = os.getenv("RECRAFT_API_KEY")

# Replace this with your actual Recraft API key
API_KEY = "HbJ8edp0Df7GACGNwn5oNHEWqzCdD2JatXiwcJalWcLWK7reyBqko91bUwrqwIRW"

# API endpoint for generating an image
API_URL = "https://external.api.recraft.ai/v1/images/generations"

def generate_image(prompt, size="1024x1024", n=1):
    """
    Generates an image using the Recraft API.
    
    :param prompt: Text describing the image to generate.
    :param size: Dimensions of the image (e.g., "1024x1024").
    :param n: Number of images to generate.
    :return: List of image URLs or an error message.
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "prompt": prompt,
        "n": n,
        "size": size,
        "model":"recraft20b",
        "response_format": "url"
    }

    try:
        response = requests.post(API_URL, json=data, headers=headers)
        response.raise_for_status()  # Raise an error for bad HTTP responses
        result = response.json()
        return [item["url"] for item in result.get("data", [])]
    except Exception as e:
        return f"Error: {e}"

def save_image(image_url, file_name):
    """
    Downloads and saves an image locally.
    
    :param image_url: URL of the image to download.
    :param file_name: Name of the file to save the image as.
    """
    try:
        response = requests.get(image_url)
        response.raise_for_status()  # Ensure the request was successful
        with open(file_name, "wb") as f:
            f.write(response.content)
        print(f"Image saved as {file_name}")
    except Exception as e:
        print(f"Failed to save the image: {e}")

if __name__ == "__main__":
    # Define the prompt and parameters
    prompt_text = "a futuristic cityscape with flying cars and neon lights"
    generated_images = generate_image(prompt=prompt_text)

    # Output the result and save images
    if isinstance(generated_images, list):
        for idx, img_url in enumerate(generated_images, start=1):
            file_name = f"generated_image_{idx}.png"
            save_image(img_url, file_name)
    else:
        print(generated_images)