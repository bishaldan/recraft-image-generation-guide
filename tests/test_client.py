import unittest

from recraft_image_generation.client import RecraftClient


class BuildPayloadTests(unittest.TestCase):
    def test_build_generation_payload_omits_none(self) -> None:
        payload = RecraftClient.build_generation_payload(
            prompt="A product photo",
            model="recraftv4",
            size="1024x1024",
            controls={"background_color": {"rgb": [255, 255, 255]}},
        )
        self.assertEqual(payload["prompt"], "A product photo")
        self.assertNotIn("style", payload)
        self.assertIn("controls", payload)

    def test_build_generation_payload_rejects_conflicting_style_fields(self) -> None:
        with self.assertRaises(ValueError):
            RecraftClient.build_generation_payload(
                prompt="Conflict",
                style="Photorealism",
                style_id="style-123",
            )

    def test_build_generation_payload_rejects_invalid_n(self) -> None:
        with self.assertRaises(ValueError):
            RecraftClient.build_generation_payload(prompt="Too many", n=7)


if __name__ == "__main__":
    unittest.main()
