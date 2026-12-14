#!/usr/bin/env python3
"""
make_jwt.py — mint a Tableau connected-app (direct trust) JWT for embedding.

How direct trust works
----------------------
Sam creates a connected app in Tableau Cloud (Settings → Connected Apps → New
connected app → Direct trust). Tableau gives three values: a CLIENT ID, a
SECRET ID and a SECRET VALUE. Your web server (never the browser) signs a short
JSON Web Token with the secret. The <tableau-viz token="..."> attribute carries
that token; Tableau checks the signature with the same secret, reads the user
in `sub`, and signs that user in silently. Row-level security and permissions
are evaluated for that user. The token may live at most 10 minutes and its
`jti` must be unique, so one token per page load.

Usage
-----
  python3 -I make_jwt.py --dry-run --user catherine.king@meridianoutfitters.example
      Prints the header and claims it would sign. Works offline, with or
      without PyJWT installed. Never prints a secret.

  export TABLEAU_CA_CLIENT_ID=...  TABLEAU_CA_SECRET_ID=...  TABLEAU_CA_SECRET=...
  python3 -I make_jwt.py --user catherine.king@meridianoutfitters.example
      Prints a signed JWT (needs: pip install PyJWT). Paste it into
      embed/index.html TOKEN, reload within 10 minutes.
"""
import argparse
import datetime as dt
import json
import os
import sys
import uuid

SCOPES_EMBED = ["tableau:views:embed", "tableau:metrics:embed"]


def build_claims(client_id: str, user: str, minutes: int, scopes: list[str]) -> dict:
    now = dt.datetime.now(dt.timezone.utc)
    return {
        "iss": client_id,                      # connected app client ID
        "sub": user,                           # Tableau username (usually the email)
        "aud": "tableau",                      # literal string required by Tableau
        "jti": str(uuid.uuid4()),              # unique per token: no replay
        "exp": int((now + dt.timedelta(minutes=minutes)).timestamp()),
        "scp": scopes,                         # what this token may do
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--user", required=True, help="Tableau username to sign in, e.g. catherine.king@meridianoutfitters.example")
    ap.add_argument("--minutes", type=int, default=5, help="token lifetime, max 10 (default 5)")
    ap.add_argument("--scope", action="append", help="extra scope, e.g. tableau:content:read (repeatable)")
    ap.add_argument("--dry-run", action="store_true", help="print claims only; no secret needed")
    a = ap.parse_args()

    if a.minutes > 10:
        print("Tableau rejects tokens valid for more than 10 minutes; use --minutes 10 or less.", file=sys.stderr)
        return 2

    client_id = os.environ.get("TABLEAU_CA_CLIENT_ID", "<client-id>")
    secret_id = os.environ.get("TABLEAU_CA_SECRET_ID", "<secret-id>")
    secret = os.environ.get("TABLEAU_CA_SECRET")
    scopes = SCOPES_EMBED + (a.scope or [])
    claims = build_claims(client_id, a.user, a.minutes, scopes)
    header = {"alg": "HS256", "typ": "JWT", "kid": secret_id, "iss": client_id}

    if a.dry_run:
        print("DRY RUN — the token that would be signed (HS256 with the connected app secret):")
        print("header :", json.dumps(header, indent=2))
        print("claims :", json.dumps(claims, indent=2))
        print(f"exp is {a.minutes} minute(s) from now = "
              f"{dt.datetime.fromtimestamp(claims['exp'], dt.timezone.utc).isoformat()}")
        try:
            import jwt  # noqa: F401
            print("PyJWT is installed: drop --dry-run and set TABLEAU_CA_* to get a real token.")
        except ImportError:
            print("PyJWT not installed (pip install PyJWT) — fine for dry-run.")
        return 0

    missing = [k for k in ("TABLEAU_CA_CLIENT_ID", "TABLEAU_CA_SECRET_ID", "TABLEAU_CA_SECRET") if not os.environ.get(k)]
    if missing:
        print("Missing environment variables:", ", ".join(missing), file=sys.stderr)
        print("Set them from Settings → Connected Apps in Tableau Cloud, or use --dry-run.", file=sys.stderr)
        return 2
    try:
        import jwt
    except ImportError:
        print("PyJWT is required for a real token: pip install PyJWT", file=sys.stderr)
        return 2
    token = jwt.encode(claims, secret, algorithm="HS256", headers={"kid": secret_id, "iss": client_id})
    print(token)
    return 0


if __name__ == "__main__":
    sys.exit(main())
