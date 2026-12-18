"""Check that the README lists every tip and points to existing tips."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
links = set(re.findall(r"\]\((?:\./)?(tips/[^)#]+\.md)(?:#[^)]*)?\)", readme))
tips = {p.relative_to(root).as_posix() for p in (root / "tips").glob("*.md")}
for path in sorted(tips - links):
    print(f"Missing README link for {path}")
for path in sorted(links - tips):
    print(f"Broken README link to {path}")
if links != tips or not tips:
    raise SystemExit(1)
print(f"README lists all {len(tips)} tips.")
