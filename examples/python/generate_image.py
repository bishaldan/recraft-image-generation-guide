from pprint import pprint

from recraft_image_generation import RecraftClient


client = RecraftClient.from_env()

response = client.generate_image(
    prompt="Editorial photo of a coffee cup on a walnut desk, warm morning light, shallow depth of field",
    model="recraftv4",
    size="4:5",
    n=1,
    negative_prompt="watermark, blurry, low contrast",
    controls={
        "colors": [{"rgb": [119, 78, 55]}, {"rgb": [235, 225, 210]}],
        "background_color": {"rgb": [247, 243, 236]},
    },
)

pprint(response)
