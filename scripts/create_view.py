#!/usr/bin/env python3
"""Create SCDEAP cdView records through /a/conf/layout/cdView/save."""

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ENDPOINT_PATH = "/a/conf/layout/cdView/save"


def parse_args():
    parser = argparse.ArgumentParser(
        description="Create a SCDEAP view config through the backend create-view API.",
    )
    parser.add_argument(
        "--input",
        help="Path to a JSON payload file. If omitted, --kind must be provided.",
    )
    parser.add_argument(
        "--kind",
        choices=("list", "detail"),
        help="Use the bundled list/detail payload template when --input is omitted.",
    )
    parser.add_argument(
        "--view-no",
        help="Override payload.viewNo before sending.",
    )
    parser.add_argument(
        "--view-name",
        help="Override payload.viewName before sending.",
    )
    parser.add_argument(
        "--module-name",
        help="Override payload.moduleName before sending.",
    )
    parser.add_argument(
        "--module-desc",
        help="Override payload.moduleDesc before sending.",
    )
    parser.add_argument(
        "--view-desc",
        help="Override payload.viewDesc before sending.",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("SCDEAP_VIEW_BASE_URL", ""),
        help="API base URL, for example http://h.fjchuangda.com:27280/scdeap. "
        "Defaults to SCDEAP_VIEW_BASE_URL.",
    )
    parser.add_argument(
        "--sid-token",
        default=os.environ.get("SCDEAP_VIEW_SID_TOKEN", ""),
        help="The sid token appended as __sid. Defaults to SCDEAP_VIEW_SID_TOKEN.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="HTTP timeout in seconds.",
    )
    parser.add_argument(
        "--output",
        help="Optional file path to save the response JSON.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the final request URL and payload without sending the request.",
    )
    return parser.parse_args()


def asset_path(kind):
    skill_dir = Path(__file__).resolve().parent.parent
    filename = "list-field-view-config.json" if kind == "list" else "detail-field-view-config.json"
    return skill_dir / "assets" / filename


def load_payload(args):
    if args.input:
        payload_path = Path(args.input)
    else:
        if not args.kind:
            raise ValueError("Either --input or --kind must be provided.")
        payload_path = asset_path(args.kind)

    try:
        return json.loads(payload_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"Payload file not found: {payload_path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in payload file: {payload_path}: {exc}") from exc


def apply_overrides(payload, args):
    if args.view_no:
        payload["viewNo"] = args.view_no
    if args.view_name:
        payload["viewName"] = args.view_name
    if args.module_name:
        payload["moduleName"] = args.module_name
    if args.module_desc:
        payload["moduleDesc"] = args.module_desc
    if args.view_desc is not None:
        payload["viewDesc"] = args.view_desc
    return payload


def validate_payload(payload):
    required = ("moduleName", "moduleDesc", "viewNo", "viewName", "viewType", "layoutType", "viewCols")
    missing = [key for key in required if key not in payload]
    if missing:
        raise ValueError(f"Payload is missing required keys: {', '.join(missing)}")
    if not isinstance(payload["viewCols"], list) or not payload["viewCols"]:
        raise ValueError("Payload.viewCols must be a non-empty list.")


def build_url(base_url, sid_token):
    if not base_url:
        raise ValueError("Missing base URL. Pass --base-url or set SCDEAP_VIEW_BASE_URL.")
    if not sid_token:
        raise ValueError("Missing sid token. Pass --sid-token or set SCDEAP_VIEW_SID_TOKEN.")

    normalized = base_url.rstrip("/")
    if ENDPOINT_PATH not in normalized:
        normalized = normalized + ENDPOINT_PATH

    parsed = urllib.parse.urlsplit(normalized)
    query = dict(urllib.parse.parse_qsl(parsed.query, keep_blank_values=True))
    query["__sid"] = sid_token
    return urllib.parse.urlunsplit(
        (parsed.scheme, parsed.netloc, parsed.path, urllib.parse.urlencode(query), parsed.fragment)
    )


def post_json(url, payload, timeout):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        text = response.read().decode("utf-8")
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return {"raw": text}


def is_success(result):
    if isinstance(result, dict):
        if "isSuccess" in result:
            return bool(result["isSuccess"])
        if "success" in result:
            return bool(result["success"])
    return True


def main():
    args = parse_args()

    try:
        payload = load_payload(args)
        payload = apply_overrides(payload, args)
        validate_payload(payload)
        url = build_url(args.base_url, args.sid_token)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    if args.dry_run:
        print(json.dumps({"url": url, "payload": payload}, ensure_ascii=False, indent=2))
        return 0

    try:
        result = post_json(url, payload, args.timeout)
    except urllib.error.HTTPError as exc:
        error_text = exc.read().decode("utf-8", errors="replace")
        print(
            json.dumps(
                {
                    "http_status": exc.code,
                    "reason": exc.reason,
                    "body": error_text,
                },
                ensure_ascii=False,
                indent=2,
            ),
            file=sys.stderr,
        )
        return 1
    except urllib.error.URLError as exc:
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    output_text = json.dumps(result, ensure_ascii=False, indent=2)
    print(output_text)

    if args.output:
        Path(args.output).write_text(output_text, encoding="utf-8")

    return 0 if is_success(result) else 1


if __name__ == "__main__":
    sys.exit(main())
