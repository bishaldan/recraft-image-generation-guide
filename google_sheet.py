# import gspread
# from oauth2client.service_account import ServiceAccountCredentials
# import os

# # Load the .env file (if you're using it for API keys)
# # load_dotenv()

# # Set up the credentials and authorize with Google Sheets API
# scope = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
# creds = ServiceAccountCredentials.from_json_keyfile_name('C:\\Users\\aayes\\OneDrive - islingtoncollege.edu.np\\Recraft image generation\\service_account_key.json', scope)
# client = gspread.authorize(creds)

# # Open the Google Sheet by name
# spreadsheet = client.open_by_key("1Rz6Ui76fQMePJZwa2aAzrBIlrWkYX5VE-vXwy2SvHp8")  # Use the actual ID of the spreadsheet
# worksheet = spreadsheet.sheet1  # Access the first sheet

# # Get all rows from the sheet
# rows = worksheet.get_all_records()

# # Loop through the rows and store the values in variables
# for index, row in enumerate(rows):
#     # Extract values from each row and store them in variables
#     prompt = row['Prompt']
#     style = row['Style']
#     substyle = row['Sub-style']
#     size = row['Image Size']
    
#     # Assuming 'Colors' is a comma-separated string like 'RGB(255, 0, 0), RGB(0, 255, 0)'
#     # colors = [eval(color) for color in row['Colors (Example: RGB(r, g, b), RGB(r, g, b)'].split(',')]  # Convert to list of tuples
#     background_color = eval(row['Background color (Example: RGB(r, g, b))'])  # Convert to tuple (r, g, b)
    
#     # Store response format (just for testing)
#     response_format = row['Response format']
    

#     print(f"Row {index + 1}:")
#     print(f"Prompt: {prompt}")
#     print(f"Style: {style}")
#     print(f"Sub-style: {substyle}")
#     print(f"Size: {size}")
#     print(f"Colors: {colors}")
#     print(f"Background Color: {background_color}")
#     print(f"Response Format: {response_format}")
#     print("------")


import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os
import re  # For regular expression handling

# Set up the credentials and authorize with Google Sheets API
scope = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
creds = ServiceAccountCredentials.from_json_keyfile_name('C:\\Users\\aayes\\OneDrive - islingtoncollege.edu.np\\Recraft image generation\\service_account_key.json', scope)
client = gspread.authorize(creds)

# Open the Google Sheet by key
spreadsheet = client.open_by_key("1Rz6Ui76fQMePJZwa2aAzrBIlrWkYX5VE-vXwy2SvHp8")  # Use the actual ID of the spreadsheet
worksheet = spreadsheet.sheet1  # Access the first sheet

# Get all rows from the sheet
rows = worksheet.get_all_records()

# Function to safely parse RGB string
def parse_rgb(rgb_str):
    # Use a regular expression to match the pattern RGB(r, g, b)
    match = re.match(r"RGB\((\d+),\s*(\d+),\s*(\d+)\)", rgb_str)
    if match:
        # Convert the matched strings to integers and return as a tuple
        return tuple(int(match.group(i)) for i in range(1, 4))
    else:
        return None  # Return None if the string does not match the expected format

# Loop through the rows and store the values in variables
for index, row in enumerate(rows):
    # Extract values from each row and store them in variables
    prompt = row['Prompt']
    style = row['Style']
    substyle = row['Sub-style']
    size = row['Image Size']
    
    # Parse the background color safely
    background_color = parse_rgb(row['Background color (Example: RGB(r, g, b))'])
    
    # Store response format (just for testing)
    response_format = row['Response format']
    
    # Printing the extracted values
    print(f"Row {index + 1}:")
    print(f"Prompt: {prompt}")
    print(f"Style: {style}")
    print(f"Sub-style: {substyle}")
    print(f"Size: {size}")
    print(f"Background Color: {background_color}")
    print(f"Response Format: {response_format}")
    print("------")
