from pprint import pprint

from recraft_image_generation import RecraftClient


client = RecraftClient.from_env()
pprint(client.get_current_user())
