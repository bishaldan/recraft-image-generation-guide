import gspread
import requests
from oauth2client.service_account import ServiceAccountCredentials
from PIL import Image
from io import BytesIO

# Authenticate using your Google Sheets API credentials
def authenticate_google_sheets():
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name('C:\\Users\\aayes\\OneDrive - islingtoncollege.edu.np\\Recraft image generation\\service_account_key.json', scope)
    client = gspread.authorize(creds)
    return client

# Convert cell reference (e.g., 'A1') to row and column index
def cell_to_indices(cell):
    column = ord(cell[0].upper()) - 65  # Convert column letter to index (A=0, B=1, ...)
    row = int(cell[1:]) - 1  # Convert row number to index (1 -> 0, 2 -> 1, ...)
    return row, column

# Fetch the image URL from Google Sheet using the sheet ID
def fetch_image_url(sheet_id, cell):
    client = authenticate_google_sheets()
    sheet = client.open_by_key(sheet_id).sheet1  # Open the sheet by its ID
    row, col = cell_to_indices(cell)  # Convert cell to row and column indices
    image_url = sheet.cell(row + 1, col + 1).value  # Fetch the URL from the specified row and column
    if image_url:
        # Extract the file ID from the URL (assuming it's a Google Drive link)
        file_id = image_url.split('/d/')[1].split('/')[0]
        direct_url = f'https://drive.google.com/uc?export=download&id={file_id}'  # Construct the direct download URL
        return direct_url
    else:
        raise ValueError("No URL found in the specified cell")

# Download the image from the URL
def download_image(image_url):
    response = requests.get(image_url)
    response.raise_for_status()  # Raise an exception if the request fails (e.g., 404 error)
    img = Image.open(BytesIO(response.content))  # Open image from bytes
    return img

# Save the downloaded image to the current directory
def save_image(img, filename='downloaded_image.png'):
    img.save(filename)  # Save the image with the specified filename

# Display the image
def display_image(img):
    img.show()

# Main function
def main():
    sheet_id = '1Rz6Ui76fQMePJZwa2aAzrBIlrWkYX5VE-vXwy2SvHp8'  # Replace with your Google Sheet ID
    cell = 'A2'  # Replace with the cell containing the image URL
    
    try:
        image_url = fetch_image_url(sheet_id, cell)  # Fetch the image URL from the Google Sheet
        print(f"Image URL fetched: {image_url}")
        
        img = download_image(image_url)  # Download the image using the URL
        save_image(img)  # Save the image to the current directory
        display_image(img)  # Display the image
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
