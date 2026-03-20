from pprint import pprint

from recraft_image_generation import RecraftClient


client = RecraftClient.from_env()

response = client.create_style(
    style="digital_illustration",
    image_paths=["reference-1.png", "reference-2.png"],
)

pprint(response)
