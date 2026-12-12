import hashlib
import json
import sys
from pathlib import Path

FILES = ["image.tar", "data/rag_people.csv", "data/rag_rules.csv"]

def sha256(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()

def record(folder):
    return {name: sha256(folder / name) for name in FILES}

if __name__ == "__main__":
    mode, location = sys.argv[1:]
    folder = Path(location)
    manifest = folder / "sha256.json"
    if mode == "write":
        manifest.write_text(json.dumps(record(folder), indent=2) + "\n")
    elif mode == "check":
        expected = json.loads(manifest.read_text())
        current = record(folder)
        for name in FILES:
            print(name, "OK" if expected.get(name) == current[name] else "FAIL")
        raise SystemExit(0 if expected == current else 1)
    else:
        raise SystemExit("选择 write 或 check")
