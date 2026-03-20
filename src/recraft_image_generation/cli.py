from __future__ import annotations

import argparse
import json
from pathlib import Path

from .client import RecraftClient


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Starter CLI for the Recraft API.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    me_parser = subparsers.add_parser("me", help="Fetch the current user and credits balance.")
    me_parser.set_defaults(handler=handle_me)

    generate_parser = subparsers.add_parser("generate", help="Generate an image from a prompt.")
    generate_parser.add_argument("--prompt", required=True)
    generate_parser.add_argument("--model", default="recraftv4")
    generate_parser.add_argument("--size", default="1024x1024")
    generate_parser.add_argument("--n", type=int, default=1)
    generate_parser.add_argument("--negative-prompt")
    generate_parser.add_argument("--style")
    generate_parser.set_defaults(handler=handle_generate)

    image_to_image_parser = subparsers.add_parser(
        "image-to-image",
        help="Generate a prompt-guided variation from an input image.",
    )
    image_to_image_parser.add_argument("--image", required=True, type=Path)
    image_to_image_parser.add_argument("--prompt", required=True)
    image_to_image_parser.add_argument("--strength", required=True, type=float)
    image_to_image_parser.add_argument("--model", default="recraftv3")
    image_to_image_parser.add_argument("--n", type=int, default=1)
    image_to_image_parser.set_defaults(handler=handle_image_to_image)

    vectorize_parser = subparsers.add_parser("vectorize", help="Convert a raster image into SVG.")
    vectorize_parser.add_argument("--image", required=True, type=Path)
    vectorize_parser.set_defaults(handler=handle_vectorize)

    return parser


def handle_me(client: RecraftClient, args: argparse.Namespace) -> dict:
    return client.get_current_user()


def handle_generate(client: RecraftClient, args: argparse.Namespace) -> dict:
    return client.generate_image(
        prompt=args.prompt,
        model=args.model,
        size=args.size,
        n=args.n,
        negative_prompt=args.negative_prompt,
        style=args.style,
    )


def handle_image_to_image(client: RecraftClient, args: argparse.Namespace) -> dict:
    return client.image_to_image(
        args.image,
        prompt=args.prompt,
        strength=args.strength,
        model=args.model,
        n=args.n,
    )


def handle_vectorize(client: RecraftClient, args: argparse.Namespace) -> dict:
    return client.vectorize(args.image)


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    client = RecraftClient.from_env()
    result = args.handler(client, args)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
