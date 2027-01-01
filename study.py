from main import compare, snapshot
from collections import Counter
from tempfile import TemporaryDirectory
from pathlib import Path


def correlate(before, after):
    events = list(compare(before, after))
    removed = {p: before[p] for kind, p in events if kind == "deleted"}
    added = {p: after[p] for kind, p in events if kind == "added"}
    a, b = Counter(removed.values()), Counter(added.values())
    targets = {h: p for p, h in added.items() if a[h] == b[h] == 1}
    for k, p in events:
        if k == "added" and added[p] in targets:
            continue
        if k == "deleted" and removed[p] in targets:
            yield "possible_move", p, targets[removed[p]]
        else:
            yield k, p, ""


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "report.txt").write_text("version 1")
        (root / "settings.ini").write_text("mode=1")
        old = snapshot(root)
        (root / "report.txt").rename(root / "archive.txt")
        (root / "settings.ini").write_text("mode=2")
        print("event,path,destination")
        for row in correlate(old, snapshot(root)):
            print(*row, sep=",")
