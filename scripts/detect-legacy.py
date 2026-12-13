"""旧配置の候補を読み取り専用で列挙する。"""
import argparse
import re
from pathlib import Path


def inspect(root):
    for name in ("docs/reports", "docs/logs", ".prompts/DRAFT"):
        if (root / name).exists():
            print(name)
    for folder in (root, root / "docs", root / ".prompts"):
        if not folder.is_dir():
            continue
        for path in sorted(folder.iterdir()):
            if not path.is_file() or path.is_symlink() or path.suffix.lower() != ".md":
                continue
            body = path.read_text(encoding="utf-8-sig")
            if path.name.lower() == "handoff.md" and (
                len(body.splitlines()) > 10 or not re.search(r"beads|bd (show|ready|list)", body, re.I)
            ):
                print(path.relative_to(root).as_posix())
            for n, line in enumerate(body.splitlines(), 1):
                if re.search(r"\.prompts[/\\]DRAFT\b|docs[/\\](reports|logs)\b", line):
                    print(f"{path.relative_to(root).as_posix()}:{n}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if not args.target.is_dir():
        parser.error("対象ディレクトリがありません")
    inspect(args.target)
