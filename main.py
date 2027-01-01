"""Which files changed since the last trusted snapshot?"""

from pathlib import Path
import hashlib, json, tempfile, argparse


def snapshot(root):
    if not root.is_dir():
        raise ValueError("Choose a directory")
    out = {}
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file():
            continue
        with p.open("rb") as f:
            out[p.relative_to(root).as_posix()] = hashlib.file_digest(
                f, "sha256"
            ).hexdigest()
    return out


def compare(old, new):
    for f in sorted(old.keys() | new.keys()):
        if old.get(f) != new.get(f):
            yield (
                (
                    "added"
                    if f not in old
                    else "deleted"
                    if f not in new
                    else "modified"
                ),
                f,
            )


def demo():
    p = argparse.ArgumentParser()
    p.add_argument("folder", nargs="?", type=Path)
    p.add_argument("--baseline", type=Path)
    p.add_argument("--init", action="store_true")
    a = p.parse_args()
    if a.folder:
        if not a.baseline or a.baseline.resolve().is_relative_to(a.folder.resolve()):
            p.error("Choose an external baseline")
        now = snapshot(a.folder)
        if a.init:
            with a.baseline.open("x") as f:
                json.dump(now, f, indent=2)
            return
        events = list(compare(json.loads(a.baseline.read_text()), now))
        for kind, path in events:
            print(json.dumps(dict(event=kind, path=path)))
        raise SystemExit(int(bool(events)))
    if a.init or a.baseline:
        p.error("Folder required")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ["policy.ini", "old.txt", "stable.txt"]:
            (root / name).write_text("v1")
        old = snapshot(root)
        (root / "policy.ini").write_text("v2")
        (root / "old.txt").unlink()
        (root / "report.csv").touch()
        for k, f in compare(old, snapshot(root)):
            print(f"{k:10} {f}")


if __name__ == "__main__":
    demo()
