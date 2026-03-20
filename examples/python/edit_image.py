from pprint import pprint

from recraft_image_generation import RecraftClient


client = RecraftClient.from_env()

# Replace this with your local file.
response = client.remove_background("input.png")
pprint(response)
