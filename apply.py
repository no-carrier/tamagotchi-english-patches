"""Apply one of this repository's verified IPS patches to a matching dump."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original Japanese .bin file")
    parser.add_argument("-o", "--output", type=Path, help="New .bin path")
    args = parser.parse_args()
    original = args.source.read_bytes()
    builds = json.loads((ROOT / "builds.json").read_text())
    key = digest(original)
    build = next((b for b in builds.values() if b["source"] == key), None)
    if build is None:
        parser.error("Unknown source SHA-256 " + key + ". Use a supported unmodified dump.")
    stem = build["build"]
    patch = (ROOT / "patches" / (stem + ".ips")).read_bytes()
    if digest(patch) != build["patch"]:
        parser.error("Patch checksum mismatch.")
    # These six patches use only literal IPS records, with no resize or RLE.
    result = bytearray(original)
    if not patch.startswith(b"PATCH") or not patch.endswith(b"EOF"):
        parser.error("Invalid IPS file.")
    pos = 5
    while patch[pos:pos+3] != b"EOF":
        offset = int.from_bytes(patch[pos:pos+3], "big")
        size = int.from_bytes(patch[pos+3:pos+5], "big")
        pos += 5
        if not size or pos + size > len(patch) or offset + size > len(result):
            parser.error("Invalid IPS record.")
        result[offset:offset+size] = patch[pos:pos+size]
        pos += size
    if pos != len(patch)-3 or digest(result) != build["output"]:
        parser.error("Output checksum mismatch.")
    target = args.output or args.source.with_name(stem + ".bin")
    with target.open("xb") as output:
        output.write(result)
    print("Verified and saved", target)


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        raise SystemExit(str(error))
