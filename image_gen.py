import requests
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get the API key and Google Sheet ID from environment variables
api_key = os.getenv("API_KEY")
sheet_id = os.getenv("SHEET_ID")

# Function to authenticate and get data from Google Sheets
def authenticate_and_read_sheet(sheet_id, range_name="Sheet1"):
    # Set up the scope and credentials for Google Sheets API
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name("C:\\Users\\aayes\\OneDrive - islingtoncollege.edu.np\\Recraft image generation\\service_account_key.json", scope)
    client = gspread.authorize(creds)
    
    # Open the Google Sheet using its ID
    sheet = client.open_by_key(sheet_id).worksheet("Sheet2")
    
    # Get all data from the sheet
    data = sheet.get_all_records()
    return pd.DataFrame(data)  # Return data as a pandas DataFrame

def download_image(image_url, save_folder="images"):
    if not os.path.exists(save_folder):
        os.makedirs(save_folder)
    
    # Extract a valid image name from the URL (e.g., use the file ID)
    if "/d/" in image_url:
        # Extract file ID for Google Drive links
        file_id = image_url.split('/d/')[1].split('/')[0]
        image_name = f"{file_id}.jpg"
    else:
        # Fallback: Use a default image name with a counter or unique identifier
        image_name = f"image_{len(os.listdir(save_folder)) + 1}.jpg"
    
    save_path = os.path.join(save_folder, image_name)
    
    # Get the direct download URL if it's a Google Drive link
    if "drive.google.com" in image_url and "/d/" in image_url:
        direct_url = f"https://drive.google.com/uc?export=download&id={file_id}"
    else:
        direct_url = image_url

    try:
        response = requests.get(direct_url, stream=True)
        if response.status_code == 200:
            with open(save_path, "wb") as file:
                for chunk in response.iter_content(chunk_size=8192):
                    file.write(chunk)
            return save_path
        else:
            print(f"Failed to download image: {image_url}, Status Code: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error downloading image: {e}")
        return None

    
# Function to delete the reference image after processing
def delete_image(image_path):
    try:
        if os.path.exists(image_path):
            os.remove(image_path)
            print(f"Deleted file: {image_path}")
        else:
            print(f"File not found for deletion: {image_path}")
    except Exception as e:
        print(f"Error deleting file {image_path}: {e}")

# Function to generate image using the Recraft API
def generate_image_with_reference(api_key, prompt, reference_image_path=None, style=None, substyle=None, size=None, colors=None, background_color=None, n=1, model="recraft20B"):
    url = "https://external.api.recraft.ai/v1/images/generations"

    payload = {
        "prompt": prompt,
        "n": n,
        "model": model
    }
    if style:
        payload["style"] = style
    if substyle:
        payload["substyle"] = substyle
    if size:
        payload["size"] = size
    if colors:
        payload.setdefault("controls", {})["colors"] = [{"rgb": color} for color in colors]
    if background_color:
        payload.setdefault("controls", {})["background_color"] = {"rgb": background_color}

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        if reference_image_path:
            with open(reference_image_path, "rb") as image_file:
                files = {"file": image_file}
                response = requests.post(url, data=payload, headers=headers, files=files)
        else:
            response = requests.post(url, json=payload, headers=headers)

        # Handle non-JSON responses gracefully
        try:
            return response.json()  # Attempt to parse as JSON
        except requests.JSONDecodeError:
            print(f"Non-JSON response received: {response.text}")
            return {"error": "Invalid response format", "status_code": response.status_code}

    except Exception as e:
        print(f"Error occurred during API request: {e}")
        return {"error": str(e), "status_code": None}


# Function to save URLs to a CSV file
def save_urls_to_csv(all_urls, filename="generated_image_urls.csv"):
    with open(filename, "w") as f:
        # Write header
        f.write("Row,Image URLs\n")
        
        # Write the URLs for each row
        for i, urls in enumerate(all_urls):
            f.write(f"{i+1},{' | '.join(urls)}\n")
    
    print(f"URLs saved to {filename}")

# Function to process the sheet and generate images
def process_and_generate_images(sheet_id, api_key):
    # Read data from Google Sheets
    df = authenticate_and_read_sheet(sheet_id)
    
    # Create a list to store URLs for saving to a file later
    all_urls = []
    
    # Iterate over rows and generate images based on the data
    for index, row in df.iterrows():
        reference_image_url = row.get("Reference Image")  # URL of the reference image if available
        reference_image_path = None

        # Download the image if a reference image URL is provided
        if reference_image_url:
            reference_image_path = download_image(reference_image_url)
        
        result = generate_image_with_reference(
            api_key=api_key,
            prompt=row["Prompt"],
            reference_image_path=reference_image_path,
            style=row.get("Style"),
            substyle=row.get("Sub-style"),
            size=row.get("Image Size"),
            colors=row.get("Colors"),
            background_color=row.get("Background color"),
            n=row.get("No of images", 1),
            model="recraft20B"
        )
        
        if "error" not in result:
            # Extract URLs from the response
            urls = [item["url"] for item in result["data"]]
            
            # Update the DataFrame with URLs
            for i, url in enumerate(urls):
                df.at[index, f"Output Image {i+1}"] = url
            df.at[index, "Status"] = "Successful"
            all_urls.append(urls)
            print(f"Row {index}: Image URLs - {', '.join(urls)}")
        else:
            df.at[index, "Status"] = "Error"
            print(f"Error for Row {index}: {result['error']}")
        
        # Delete the reference image after processing
        if reference_image_path:
            delete_image(reference_image_path)
    
    save_urls_to_csv(all_urls)

# Example usage
process_and_generate_images(sheet_id, api_key)
