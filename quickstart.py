"""List active Hostlinku models and send a single Chat Completions prompt."""

import argparse
import getpass
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

API = "https://api.hostlinku.com/v1"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


http = build_opener(NoRedirect)


def call(path, key, payload=None):
    request = Request(
        API + path,
        data=json.dumps(payload).encode("utf-8") if payload is not None else None,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
    )
    try:
        with http.open(request, timeout=60) as response:
            return json.load(response)
    except HTTPError as error:
        request_id = error.headers.get("x-request-id")
        hint = {
            401: "Check your Hostlinku API key.",
            404: "Run --list to check active model IDs.",
            429: "You may have hit a rate limit. Check your Console.",
        }.get(error.code, "See the Request Logs in your Console.")
        suffix = f" Request ID: {request_id}" if request_id else ""
        raise SystemExit(f"Hostlinku returned HTTP {error.code}. {hint}{suffix}") from None
    except (URLError, TimeoutError):
        raise SystemExit("Could not reach the Hostlinku API. Check your connection.") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="list active Hostlinku model IDs")
    parser.add_argument("--model", help="Hostlinku model ID (e.g. deepseek-v4-1-flash)")
    parser.add_argument("--prompt", help="short text prompt for the selected model")
    args = parser.parse_args()
    if not args.list and not (args.model and args.prompt):
        parser.error("use --list or supply both --model and --prompt")

    key = os.environ.get("HOSTLINKU_API_KEY") or getpass.getpass("Hostlinku API key: ")
    if not key.strip():
        parser.error("a Hostlinku API key is required")

    if args.list:
        catalog = call("/models", key.strip())
        if catalog.get("service_mode"):
            print(f"Service Mode: {catalog['service_mode']}")
        for model in catalog.get("data", []):
            print(model["id"])
        return

    result = call(
        "/chat/completions",
        key.strip(),
        {
            "model": args.model,
            "messages": [{"role": "user", "content": args.prompt}],
            "max_tokens": 256,
        },
    )
    message = (result.get("choices") or [{}])[0].get("message", {})
    content = message.get("content")
    if isinstance(content, str) and content:
        print(content)
    else:
        raise SystemExit("The API did not return a text reply. Try another chat model.")


if __name__ == "__main__":
    main()