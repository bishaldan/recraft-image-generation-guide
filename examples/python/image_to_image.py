from pprint import pprint

from recraft_image_generation import RecraftClient


client = RecraftClient.from_env()

response = client.image_to_image(
    "input.png",
    prompt="Turn this scene into a winter campaign photo with frosted glass and soft blue daylight",
    strength=0.25,
    model="recraftv3",
)

pprint(response)
