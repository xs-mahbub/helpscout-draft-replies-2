#!/usr/bin/env python3
import argparse
import json
import urllib.parse
import urllib.request


TOKEN_URL = "https://api.helpscout.net/v2/oauth2/token"
CONVERSATION_URL = "https://api.helpscout.net/v2/conversations/{conversation_id}"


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


def main() -> int:
    parser = argparse.ArgumentParser(description="Get Help Scout conversation details")
    parser.add_argument("--client-id", required=True)
    parser.add_argument("--client-secret", required=True)
    parser.add_argument("--conversation-id", required=True)
    args = parser.parse_args()

    token = fetch_token(args.client_id, args.client_secret)
    req = urllib.request.Request(
        CONVERSATION_URL.format(conversation_id=args.conversation_id),
        headers={"Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode())

    customer = payload.get("_embedded", {}).get("primaryCustomer") or {}
    threads = payload.get("_embedded", {}).get("threads") or []
    latest_staff_reply = None
    for thread in reversed(threads):
        created_by = thread.get("createdBy") or {}
        if created_by.get("type") == "user":
            latest_staff_reply = {
                "id": thread.get("id"),
                "createdBy": created_by,
                "body": thread.get("body"),
            }
            break

    result = {
        "id": payload.get("id"),
        "number": payload.get("number"),
        "subject": payload.get("subject"),
        "status": payload.get("status"),
        "preview": payload.get("preview"),
        "customer_id": customer.get("id"),
        "customer_email": customer.get("email"),
        "has_staff_reply": latest_staff_reply is not None,
        "latest_staff_reply": latest_staff_reply,
    }
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
