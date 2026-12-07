#!/usr/bin/env python3
"""
Encrypt SecureRepoGuard's private_security_report.md with AES-256-GCM
(PBKDF2-HMAC-SHA256 key derivation) so it can be hosted safely on GitHub Pages
and decrypted 100% client-side in private-report.html via Web Crypto API.

Token resolution order:
  1. Explicit `report_token` argument
  2. `PRIVATE_REPORT_TOKEN` environment variable (or loaded from repo `.env`)
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT_PATH = BASE_DIR / "data" / "private_security_report.enc.json"

SOURCE_REPO = "wenchiehlee/SecureRepoGuard"
SOURCE_BRANCH = "master"
SOURCE_PATH = "reports/private_security_report.md"

ENVELOPE_VERSION = 1
KDF_NAME = "PBKDF2-SHA256"
KDF_ITERATIONS = 210_000
CIPHER_NAME = "AES-256-GCM"
SALT_BYTES = 16
IV_BYTES = 12
KEY_BYTES = 32


def load_env_file(base_dir: Path = BASE_DIR) -> None:
    """Load key-value pairs from .env without overriding existing env vars."""
    env_file = base_dir / ".env"
    if not env_file.exists():
        return
    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip("'").strip('"')
            if key and key not in os.environ:
                os.environ[key] = val


def _get_github_token() -> str:
    load_env_file()
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token
    try:
        proc = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True,
            text=True,
            check=True,
        )
        return proc.stdout.strip()
    except Exception:
        return ""


def _derive_key(token: str, salt: bytes, iterations: int = KDF_ITERATIONS) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_BYTES,
        salt=salt,
        iterations=iterations,
    )
    return kdf.derive(token.encode("utf-8"))


def encrypt_markdown(
    markdown_text: str,
    token: str,
    *,
    metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Encrypt markdown_text with PBKDF2-HMAC-SHA256 + AES-256-GCM."""
    if not token or not token.strip():
        raise ValueError("Encryption token must be a non-empty string.")
    salt = os.urandom(SALT_BYTES)
    iv = os.urandom(IV_BYTES)
    key = _derive_key(token, salt, KDF_ITERATIONS)
    ciphertext = AESGCM(key).encrypt(iv, markdown_text.encode("utf-8"), None)

    envelope: dict[str, Any] = {
        "version": ENVELOPE_VERSION,
        "kdf": KDF_NAME,
        "iterations": KDF_ITERATIONS,
        "cipher": CIPHER_NAME,
        "salt": base64.b64encode(salt).decode("ascii"),
        "iv": base64.b64encode(iv).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
        "encrypted_at": datetime.now(timezone.utc).isoformat(),
    }
    if metadata:
        envelope.update(metadata)
    return envelope


def decrypt_payload(payload: dict[str, Any], token: str) -> str:
    """Decrypt an AES-256-GCM envelope produced by encrypt_markdown."""
    salt = base64.b64decode(payload["salt"])
    iv = base64.b64decode(payload["iv"])
    ciphertext = base64.b64decode(payload["ciphertext"])
    iterations = int(payload.get("iterations", KDF_ITERATIONS))
    key = _derive_key(token, salt, iterations)
    plaintext = AESGCM(key).decrypt(iv, ciphertext, None)
    return plaintext.decode("utf-8")


def _extract_report_generated_at(markdown_text: str) -> str:
    """Extract only the non-sensitive Generated at timestamp from report header."""
    for line in markdown_text.splitlines()[:10]:
        m = re.search(r"\*\*Generated at\*\*:\s*`([^`]+)`", line)
        if m:
            return m.group(1).strip()
    return ""


def fetch_and_encrypt_private_report(
    session: requests.Session | None = None,
    *,
    github_token: str | None = None,
    report_token: str | None = None,
    output_path: Path = DEFAULT_OUTPUT_PATH,
    force: bool = False,
) -> bool:
    """Fetch reports/private_security_report.md from SecureRepoGuard and encrypt it."""
    load_env_file()
    token = (report_token or os.environ.get("PRIVATE_REPORT_TOKEN") or "").strip()
    if not token:
        print(
            "Warning: PRIVATE_REPORT_TOKEN not set in env/.env; skipping private report encryption.",
            file=sys.stderr,
        )
        return False

    own_session = session is None
    if session is None:
        gh_tok = (github_token or _get_github_token()).strip()
        if not gh_tok:
            print(
                "Warning: GITHUB_TOKEN/GH_TOKEN unavailable; cannot fetch SecureRepoGuard report.",
                file=sys.stderr,
            )
            return False
        session = requests.Session()
        session.headers.update(
            {
                "Authorization": f"Bearer {gh_tok}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            }
        )

    try:
        api_url = (
            f"https://api.github.com/repos/{SOURCE_REPO}/contents/{SOURCE_PATH}"
            f"?ref={SOURCE_BRANCH}"
        )
        resp = session.get(api_url, timeout=25)
        if resp.status_code != 200:
            print(
                f"Warning: Failed to fetch {SOURCE_REPO}/{SOURCE_PATH} "
                f"(HTTP {resp.status_code}).",
                file=sys.stderr,
            )
            return False

        body = resp.json() or {}
        blob_sha = body.get("sha", "")

        # Avoid noisy git diffs if upstream blob SHA is unchanged and existing
        # ciphertext still decrypts cleanly with the current token.
        if not force and blob_sha and output_path.exists():
            try:
                existing = json.loads(output_path.read_text(encoding="utf-8"))
                if (
                    existing.get("version") == ENVELOPE_VERSION
                    and existing.get("source_sha") == blob_sha
                    and existing.get("iterations") == KDF_ITERATIONS
                ):
                    decrypt_payload(existing, token)
                    print(
                        f"[*] Encrypted private report already up to date "
                        f"(sha={blob_sha[:7]}), skipping rewrite."
                    )
                    return True
            except (InvalidTag, ValueError, KeyError, json.JSONDecodeError):
                pass

        raw_b64 = body.get("content", "")
        if raw_b64:
            markdown_text = base64.b64decode(raw_b64).decode("utf-8")
        elif body.get("download_url"):
            dl = session.get(body["download_url"], timeout=25)
            dl.raise_for_status()
            markdown_text = dl.text
        else:
            print(
                f"Warning: Empty content returned for {SOURCE_REPO}/{SOURCE_PATH}.",
                file=sys.stderr,
            )
            return False

        envelope = encrypt_markdown(
            markdown_text,
            token,
            metadata={
                "source_repo": SOURCE_REPO,
                "source_path": SOURCE_PATH,
                "source_branch": SOURCE_BRANCH,
                "source_sha": blob_sha,
                "report_generated_at": _extract_report_generated_at(markdown_text),
            },
        )
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            json.dumps(envelope, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(
            f"[+] Encrypted private security report -> {output_path} "
            f"(sha={blob_sha[:7]}, cipher={CIPHER_NAME}, kdf={KDF_NAME}@{KDF_ITERATIONS})"
        )
        return True
    except Exception as exc:
        print(f"Warning: Could not encrypt private security report: {exc}", file=sys.stderr)
        return False
    finally:
        if own_session and session is not None:
            session.close()


def verify_encrypted_file(output_path: Path = DEFAULT_OUTPUT_PATH) -> bool:
    """Verify round-trip decryption succeeds with PRIVATE_REPORT_TOKEN and fails with wrong token."""
    load_env_file()
    token = (os.environ.get("PRIVATE_REPORT_TOKEN") or "").strip()
    if not token:
        print("Error: PRIVATE_REPORT_TOKEN not set.", file=sys.stderr)
        return False
    payload = json.loads(output_path.read_text(encoding="utf-8"))
    plaintext = decrypt_payload(payload, token)
    if not plaintext.startswith("# "):
        print("Error: Decrypted payload does not look like expected Markdown report.", file=sys.stderr)
        return False
    try:
        decrypt_payload(payload, token + "_wrong")
        print("Error: Wrong token unexpectedly decrypted payload!", file=sys.stderr)
        return False
    except InvalidTag:
        pass
    print(
        f"[✓] Verified {output_path}: AES-256-GCM decryption OK "
        f"({len(plaintext)} chars), wrong-token rejected."
    )
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Encrypt SecureRepoGuard private report for Pipeline-Deck.")
    parser.add_argument("--force", action="store_true", help="Re-encrypt even if source SHA matches.")
    parser.add_argument("--verify", action="store_true", help="Verify round-trip decryption after encrypting.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_PATH, help="Output JSON path.")
    args = parser.parse_args()

    ok = fetch_and_encrypt_private_report(output_path=args.output, force=args.force)
    if not ok:
        return 1
    if args.verify:
        return 0 if verify_encrypted_file(args.output) else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
