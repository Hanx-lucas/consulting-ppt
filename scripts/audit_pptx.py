#!/usr/bin/env python3
"""Report editable OOXML objects in presentation order. Does not render or judge visual quality."""
import argparse
import posixpath
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

NS = dict(p="http://schemas.openxmlformats.org/presentationml/2006/main",
          a="http://schemas.openxmlformats.org/drawingml/2006/main",
          c="http://schemas.openxmlformats.org/drawingml/2006/chart",
          r="http://schemas.openxmlformats.org/officeDocument/2006/relationships")
ID = "{%s}id" % NS["r"]

def audit(file):
    with zipfile.ZipFile(file) as z:
        names = set(z.namelist())
        def tree(path):
            return ET.fromstring(z.read(path))
        def rels(path):
            relpath = posixpath.join(posixpath.dirname(path), "_rels", posixpath.basename(path) + ".rels")
            if relpath not in names:
                return {}
            return {x.get("Id"): posixpath.normpath(posixpath.join(posixpath.dirname(path), x.get("Target"))).lstrip("/")
                    for x in tree(relpath) if x.get("TargetMode") != "External"}
        main = "ppt/presentation.xml"
        order = [rels(main)[s.attrib[ID]] for s in tree(main).findall("./p:sldIdLst/p:sldId", NS)]
        rows = []
        for path in order:
            slide = tree(path)
            links = rels(path)
            native = slide.findall(".//c:chart", NS)
            embedded = 0
            for ref in native:
                cp = links.get(ref.get(ID))
                if cp not in names:
                    continue
                clinks = rels(cp)
                for ext in tree(cp).findall(".//c:externalData", NS):
                    wp = clinks.get(ext.get(ID), "")
                    if wp in names and re.search(r"\.(xlsx|xlsm|xlsb|xls)$", wp, re.I):
                        embedded += 1
                        break
            rows.append(dict(text=sum(1 for s in slide.findall(".//p:sp", NS)
                                      if any((n.text or "").strip() for n in s.findall(".//a:t", NS))),
                             tables=len(slide.findall(".//a:tbl", NS)), charts=len(native),
                             embedded=embedded, pictures=len(slide.findall(".//p:pic", NS)),
                             shapes=len(slide.findall(".//p:sp", NS)) + len(slide.findall(".//p:cxnSp", NS))))
        return rows

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("--expect-slides", type=int)
    args = p.parse_args()
    rows = audit(args.file)
    keys = ("text", "tables", "charts", "embedded", "pictures", "shapes")
    print("page\t" + "\t".join(keys))
    totals = Counter()
    for i, row in enumerate(rows, 1):
        print(str(i) + "\t" + "\t".join(str(row[k]) for k in keys))
        totals.update(row)
    print(f"slides={len(rows)} " + " ".join(f"{k}={totals[k]}" for k in keys))
    if args.expect_slides is not None and args.expect_slides != len(rows):
        print("页数与指定值不同", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
