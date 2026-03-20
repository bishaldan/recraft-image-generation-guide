from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

JsonDict = dict[str, Any]


class RecraftClient:
    """Minimal Recraft REST client for public examples and starter projects."""

    def __init__(
        self,
        api_token: str,
        *,
        base_url: str = "https://external.api.recraft.ai/v1",
        timeout: int = 60,
    ) -> None:
        if not api_token:
            raise ValueError("A Recraft API token is required.")
        self.api_token = api_token
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {self.api_token}"})

    @classmethod
    def from_env(cls) -> "RecraftClient":
        load_dotenv()
        return cls(api_token=os.getenv("RECRAFT_API_TOKEN", ""))

    def get_current_user(self) -> JsonDict:
        return self._request("GET", "/users/me")

    def generate_image(
        self,
        *,
        prompt: str,
        model: str = "recraftv4",
        size: str = "1024x1024",
        n: int = 1,
        style: str | None = None,
        style_id: str | None = None,
        negative_prompt: str | None = None,
        controls: JsonDict | None = None,
        text_layout: list[JsonDict] | None = None,
        response_format: str = "url",
        image_format: str | None = None,
        random_seed: int | str | None = None,
    ) -> JsonDict:
        payload = self.build_generation_payload(
            prompt=prompt,
            model=model,
            size=size,
            n=n,
            style=style,
            style_id=style_id,
            negative_prompt=negative_prompt,
            controls=controls,
            text_layout=text_layout,
            response_format=response_format,
            image_format=image_format,
            random_seed=random_seed,
        )
        return self._request("POST", "/images/generations", json=payload)

    def vectorize(self, image_path: str | Path, *, response_format: str = "url") -> JsonDict:
        return self._multipart_request(
            "/images/vectorize",
            files={"file": self._open_file(image_path)},
            data={"response_format": response_format},
        )

    def remove_background(self, image_path: str | Path, *, response_format: str = "url") -> JsonDict:
        return self._multipart_request(
            "/images/removeBackground",
            files={"file": self._open_file(image_path)},
            data={"response_format": response_format},
        )

    def crisp_upscale(self, image_path: str | Path, *, response_format: str = "url") -> JsonDict:
        return self._multipart_request(
            "/images/crispUpscale",
            files={"file": self._open_file(image_path)},
            data={"response_format": response_format},
        )

    def creative_upscale(self, image_path: str | Path, *, response_format: str = "url") -> JsonDict:
        return self._multipart_request(
            "/images/creativeUpscale",
            files={"file": self._open_file(image_path)},
            data={"response_format": response_format},
        )

    def variate_image(
        self,
        image_path: str | Path,
        *,
        size: str,
        n: int = 1,
        response_format: str = "url",
        image_format: str | None = None,
        random_seed: int | str | None = None,
    ) -> JsonDict:
        return self._multipart_request(
            "/images/variateImage",
            files={"image": self._open_file(image_path)},
            data=self._clean_dict(
                {
                    "size": size,
                    "n": n,
                    "response_format": response_format,
                    "image_format": image_format,
                    "random_seed": random_seed,
                }
            ),
        )

    def erase_region(
        self,
        image_path: str | Path,
        mask_path: str | Path,
        *,
        response_format: str = "url",
    ) -> JsonDict:
        return self._multipart_request(
            "/images/eraseRegion",
            files={
                "image": self._open_file(image_path),
                "mask": self._open_file(mask_path),
            },
            data={"response_format": response_format},
        )

    def inpaint(
        self,
        image_path: str | Path,
        mask_path: str | Path,
        *,
        prompt: str,
        model: str = "recraftv3",
        n: int = 1,
        style: str | None = None,
        style_id: str | None = None,
        negative_prompt: str | None = None,
        controls: JsonDict | None = None,
        text_layout: list[JsonDict] | None = None,
        response_format: str = "url",
    ) -> JsonDict:
        return self._multipart_request(
            "/images/inpaint",
            files={
                "image": self._open_file(image_path),
                "mask": self._open_file(mask_path),
            },
            data=self._clean_dict(
                {
                    "prompt": prompt,
                    "model": model,
                    "n": n,
                    "style": style,
                    "style_id": style_id,
                    "negative_prompt": negative_prompt,
                    "controls": controls,
                    "text_layout": text_layout,
                    "response_format": response_format,
                }
            ),
        )

    def image_to_image(
        self,
        image_path: str | Path,
        *,
        prompt: str,
        strength: float,
        model: str = "recraftv3",
        n: int = 1,
        style: str | None = None,
        style_id: str | None = None,
        negative_prompt: str | None = None,
        controls: JsonDict | None = None,
        text_layout: list[JsonDict] | None = None,
        response_format: str = "url",
    ) -> JsonDict:
        return self._multipart_request(
            "/images/imageToImage",
            files={"image": self._open_file(image_path)},
            data=self._clean_dict(
                {
                    "prompt": prompt,
                    "strength": strength,
                    "model": model,
                    "n": n,
                    "style": style,
                    "style_id": style_id,
                    "negative_prompt": negative_prompt,
                    "controls": controls,
                    "text_layout": text_layout,
                    "response_format": response_format,
                }
            ),
        )

    def replace_background(
        self,
        image_path: str | Path,
        *,
        prompt: str,
        model: str = "recraftv3",
        n: int = 1,
        style: str | None = None,
        style_id: str | None = None,
        negative_prompt: str | None = None,
        controls: JsonDict | None = None,
        text_layout: list[JsonDict] | None = None,
        response_format: str = "url",
    ) -> JsonDict:
        return self._multipart_request(
            "/images/replaceBackground",
            files={"image": self._open_file(image_path)},
            data=self._clean_dict(
                {
                    "prompt": prompt,
                    "model": model,
                    "n": n,
                    "style": style,
                    "style_id": style_id,
                    "negative_prompt": negative_prompt,
                    "controls": controls,
                    "text_layout": text_layout,
                    "response_format": response_format,
                }
            ),
        )

    def generate_background(
        self,
        image_path: str | Path,
        mask_path: str | Path,
        *,
        prompt: str,
        model: str = "recraftv3",
        n: int = 1,
        style: str | None = None,
        style_id: str | None = None,
        negative_prompt: str | None = None,
        controls: JsonDict | None = None,
        text_layout: list[JsonDict] | None = None,
        response_format: str = "url",
    ) -> JsonDict:
        return self._multipart_request(
            "/images/generateBackground",
            files={
                "image": self._open_file(image_path),
                "mask": self._open_file(mask_path),
            },
            data=self._clean_dict(
                {
                    "prompt": prompt,
                    "model": model,
                    "n": n,
                    "style": style,
                    "style_id": style_id,
                    "negative_prompt": negative_prompt,
                    "controls": controls,
                    "text_layout": text_layout,
                    "response_format": response_format,
                }
            ),
        )

    def create_style(
        self,
        *,
        style: str,
        image_paths: list[str | Path],
    ) -> JsonDict:
        if not image_paths:
            raise ValueError("At least one image is required to create a style.")
        if len(image_paths) > 5:
            raise ValueError("A maximum of 5 images can be used to create a style.")

        files = {
            f"file{index + 1}": self._open_file(path)
            for index, path in enumerate(image_paths)
        }
        return self._multipart_request("/styles", files=files, data={"style": style})

    @staticmethod
    def build_generation_payload(
        *,
        prompt: str,
        model: str = "recraftv4",
        size: str = "1024x1024",
        n: int = 1,
        style: str | None = None,
        style_id: str | None = None,
        negative_prompt: str | None = None,
        controls: JsonDict | None = None,
        text_layout: list[JsonDict] | None = None,
        response_format: str = "url",
        image_format: str | None = None,
        random_seed: int | str | None = None,
    ) -> JsonDict:
        if style and style_id:
            raise ValueError("Use either 'style' or 'style_id', not both.")
        if not prompt:
            raise ValueError("Prompt must not be empty.")
        if not 1 <= n <= 6:
            raise ValueError("n must be between 1 and 6.")
        return RecraftClient._clean_dict(
            {
                "prompt": prompt,
                "model": model,
                "size": size,
                "n": n,
                "style": style,
                "style_id": style_id,
                "negative_prompt": negative_prompt,
                "controls": controls,
                "text_layout": text_layout,
                "response_format": response_format,
                "image_format": image_format,
                "random_seed": random_seed,
            }
        )

    def _request(self, method: str, path: str, **kwargs: Any) -> JsonDict:
        response = self.session.request(
            method=method,
            url=f"{self.base_url}{path}",
            timeout=self.timeout,
            **kwargs,
        )
        self._raise_for_status(response)
        return response.json()

    def _multipart_request(
        self,
        path: str,
        *,
        files: dict[str, Any],
        data: JsonDict | None = None,
    ) -> JsonDict:
        try:
            response = self.session.post(
                f"{self.base_url}{path}",
                files=files,
                data=self._encode_form_fields(data or {}),
                timeout=self.timeout,
            )
            self._raise_for_status(response)
            return response.json()
        finally:
            for file_obj in files.values():
                if hasattr(file_obj, "close"):
                    file_obj.close()

    @staticmethod
    def _encode_form_fields(data: JsonDict) -> JsonDict:
        encoded: JsonDict = {}
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                encoded[key] = json.dumps(value)
            else:
                encoded[key] = value
        return encoded

    @staticmethod
    def _open_file(path: str | Path) -> Any:
        return open(Path(path), "rb")

    @staticmethod
    def _clean_dict(payload: JsonDict) -> JsonDict:
        return {key: value for key, value in payload.items() if value is not None}

    @staticmethod
    def _raise_for_status(response: requests.Response) -> None:
        try:
            response.raise_for_status()
        except requests.HTTPError as exc:
            detail = response.text.strip()
            raise requests.HTTPError(
                f"{exc}. Response body: {detail}",
                response=response,
            ) from exc
