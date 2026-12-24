import argparse
import shutil
from pathlib import Path


def normalize(name: str) -> str:
    n = name.lower()
    for ch in [" ", "-", "_", "."]:
        n = n.replace(ch, "")
    return n

def organize(root, copy=False):
    name_to_subdir = {}
    for sub in root.iterdir():
        if sub.is_dir() and not sub.is_symlink() and sub.resolve() == sub:
            for pattern in ("*.docx", "*.doc"):
                for w in sub.glob(pattern):
                    if w.is_file() and not w.is_symlink():
                        name_to_subdir.setdefault(normalize(w.stem), set()).add(sub)

    for pdf in root.glob("*.pdf"):
        if not pdf.is_file() or pdf.is_symlink():
            continue
        key = normalize(pdf.stem)
        matches = name_to_subdir.get(key, set())
        if not key or len(matches) != 1:
            print("Skipped", pdf.name, len(matches), "matching folders")
            continue
        dest = next(iter(matches)) / pdf.name
        if dest.exists():
            print("Already exists", dest)
        elif copy:
            with pdf.open("rb") as source, dest.open("xb") as target:
                shutil.copyfileobj(source, target)
            print("Copied", dest)
        else:
            print("Would copy", dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pair PDFs with Word drafts")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--copy", action="store_true")
    args = parser.parse_args()
    organize(args.folder.resolve(), args.copy)
