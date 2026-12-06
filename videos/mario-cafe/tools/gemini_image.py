#!/usr/bin/env python3
"""Minimal Gemini image adapter via the OpenAI-compatible endpoint.

The API key is injected by the environment's network proxy (Authorization header),
so no key is read here. One request per call, no automatic retries.

Usage: gemini_image.py --prompt-file P --output OUT.png [--reference IMG ...] [--model M]
"""
import argparse, base64, json, mimetypes, re, sys, urllib.request, urllib.error
from pathlib import Path

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"


def data_url(path):
    mime = mimetypes.guess_type(path)[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


def find_images(obj):
    """Return base64 payloads of any data:image URLs / b64 fields in the response."""
    found = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("b64_json",) and isinstance(v, str):
                found.append(v)
            else:
                found += find_images(v)
    elif isinstance(obj, list):
        for v in obj:
            found += find_images(v)
    elif isinstance(obj, str):
        found += re.findall(r"data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)", obj)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--reference", action="append", default=[])
    ap.add_argument("--model", default="gemini-nano-banana-2.1")
    a = ap.parse_args()

    content = [{"type": "text", "text": Path(a.prompt_file).read_text()}]
    for r in a.reference:
        content.append({"type": "image_url", "image_url": {"url": data_url(r)}})
    body = {"model": a.model, "messages": [{"role": "user", "content": content}],
            "modalities": ["image", "text"]}
    out = Path(a.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json",
                                          "Authorization": "Bearer proxy-injected"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode()[:1500]); sys.exit(1)
    out.with_suffix(".response.json").write_text(json.dumps(
        resp, default=str)[:4000] if False else json.dumps(
        {k: v for k, v in resp.items() if k != "choices"} | {"n_choices": len(resp.get("choices", []))}))
    imgs = find_images(resp)
    if not imgs:
        print("NO IMAGE. Response excerpt:", json.dumps(resp)[:1500]); sys.exit(2)
    out.write_bytes(base64.b64decode(imgs[0]))
    print("saved", out, len(imgs), "image(s)")


if __name__ == "__main__":
    main()
