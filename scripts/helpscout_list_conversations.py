#!/usr/bin/env python3
import argparse
import json
import urllib.parse
import urllib.request


TOKEN_URL = "https://api.helpscout.net/v2/oauth2/token"
CONVERSATIONS_URL = "https://api.helpscout.net/v2/conversations"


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


def fetch_page(access_token: str, status: str, page: int) -> dict:
    query = urllib.parse.urlencode({"status": status, "page": page})
    req = urllib.request.Request(
        f"{CONVERSATIONS_URL}?{query}",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def is_unassigned(conversation: dict) -> bool:
    return not conversation.get("assignedTo")


def main() -> int:
    parser = argparse.ArgumentParser(description="List Help Scout conversations")
    parser.add_argument("--client-id", required=True)
    parser.add_argument("--client-secret", required=True)
    parser.add_argument("--status", default="active")
    parser.add_argument("--pages", type=int, default=10)
    parser.add_argument("--unassigned-only", action="store_true")
    args = parser.parse_args()

    token = fetch_token(args.client_id, args.client_secret)
    results = []
    for page in range(1, args.pages + 1):
        payload = fetch_page(token, args.status, page)
        conversations = payload.get("_embedded", {}).get("conversations", [])
        if not conversations:
            break
        for conv in conversations:
            if args.unassigned_only and not is_unassigned(conv):
                continue
            results.append(
                {
                    "id": conv.get("id"),
                    "number": conv.get("number"),
                    "subject": conv.get("subject"),
                    "status": conv.get("status"),
                    "createdAt": conv.get("createdAt"),
                    "customer": (conv.get("_embedded", {}).get("primaryCustomer") or {}).get("email"),
                    "assignedTo": conv.get("assignedTo"),
                }
            )
    print(json.dumps(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
