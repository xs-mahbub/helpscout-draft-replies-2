#!/usr/bin/env python3
import argparse
import json
import sys
import urllib.parse
import urllib.request


TOKEN_URL = "https://api.helpscout.net/v2/oauth2/token"
REPLY_URL = "https://api.helpscout.net/v2/conversations/{conversation_id}/reply"


def fetch_token(client_id: str, client_secret: str) -> str:
    data = urllib.parse.urlencode(
        {
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret,
        }
    ).encode()
    req = urllib.request.Request(
        TOKEN_URL,
        data=data,
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())["access_token"]


def create_draft(access_token: str, conversation_id: int, customer_id: int, text: str) -> dict:
    payload = json.dumps(
        {
            "text": text,
            "draft": True,
            "customer": {"id": customer_id},
        }
    ).encode()
    req = urllib.request.Request(
        REPLY_URL.format(conversation_id=conversation_id),
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return {
            "status": resp.status,
            "resource_id": resp.headers.get("Resource-ID") or resp.headers.get("Resource-Id"),
        }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a Help Scout draft reply")
    parser.add_argument("--client-id", required=True)
    parser.add_argument("--client-secret", required=True)
    parser.add_argument("--conversation-id", type=int, required=True)
    parser.add_argument("--customer-id", type=int, required=True)
    parser.add_argument("--text")
    parser.add_argument(
        "--text-file",
        help="Path to a UTF-8 text file containing the draft body",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if bool(args.text) == bool(args.text_file):
        print("Provide exactly one of --text or --text-file", file=sys.stderr)
        return 2

    if args.text_file:
        with open(args.text_file, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = args.text

    token = fetch_token(args.client_id, args.client_secret)
    result = create_draft(token, args.conversation_id, args.customer_id, text)
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
