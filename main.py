"""Copy the committed front page to the grader's output directory.

Stdlib only. The entry image is drawn at build time and committed as
entry.png; this program copies it byte for byte to /output/entry.png,
then checks the copy is a whole PNG under the 1 MiB cap whose digest
matches the committed file, so both grader runs write identical bytes.
"""
from hashlib import sha256
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST_DIR = Path("/output")
EXPECTED_DIGEST = "75cc7859217a05aa98be8c236d4c10983cc5e7f2929d424ed293a15a94da79f5"
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def digest_of(path):
    h = sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def run():
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png does not start with the PNG magic bytes")
    if digest_of(SOURCE) != EXPECTED_DIGEST:
        raise SystemExit("entry.png digest does not match the committed image")
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    target = DEST_DIR / "entry.png"
    target.write_bytes(data)
    if digest_of(target) != EXPECTED_DIGEST:
        raise SystemExit("copied entry.png digest mismatch")
    print(f"wrote {target} ({len(data)} bytes, sha256 {EXPECTED_DIGEST[:12]}...)")


if __name__ == "__main__":
    run()
