import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s00, s01_02, s03_04, s05_06, s07_10, s11_13, s14_16, s17_20, s21_23
from lib import REGISTRY, ROOT

s00.build_early()
for m in (s01_02, s03_04, s05_06, s07_10, s11_13, s14_16, s17_20, s21_23):
    m.build()
s00.build_late()
# final link check after ALL files exist (related docs + inline markdown links)
import re
broken = []
for d in REGISTRY:
    full = os.path.join(ROOT, d["path"])
    txt = open(full, encoding="utf-8").read()
    for m in re.finditer(r"\]\(([^)#\s]+\.md)\)", txt):
        tgt = os.path.normpath(os.path.join(os.path.dirname(full), m.group(1)))
        if not os.path.exists(tgt):
            broken.append((d["path"], m.group(1)))
print("documents:", len(REGISTRY))
print("broken links:", len(broken))
for b in broken[:40]: print("  ", b)
