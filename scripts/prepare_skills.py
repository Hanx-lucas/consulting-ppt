#!/usr/bin/env python3
"""Verify and unpack bundled source snapshots with the Python standard library only."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import tempfile
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
VENDOR = BASE / "vendor"

def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""):
            sha.update(b)
    return sha.hexdigest()

def unpack(skill, target, check):
    name = skill["id"]
    final = target / name
    if check:
        if not (final / "SKILL.md").is_file() or digest(final / "SKILL.md") != skill["entry_sha256"]:
            raise ValueError(f"{name}: 缺失或入口与锁定版本不符")
    with tempfile.TemporaryDirectory(prefix="consulting-skill-") as td:
        cat = Path(td) / "bundle.zip"
        with cat.open("wb") as dst:
            for part in skill["parts"]:
                f = VENDOR / part["file"]
                if f.stat().st_size != part["bytes"] or digest(f) != part["sha256"]:
                    raise ValueError(f"{name}: 压缩包校验失败 {f.name}")
                with f.open("rb") as src:
                    shutil.copyfileobj(src, dst)
        if digest(cat) != skill["sha256"]:
            raise ValueError(f"{name}: 完整 ZIP 校验失败")
        with ZipFile(cat) as archive:
            infos = archive.infolist()
            if len(infos) != skill["files"] or len({i.filename for i in infos}) != len(infos):
                raise ValueError(f"{name}: 成员数不符")
            for info in infos:
                rel = PurePosixPath(info.filename)
                if rel.is_absolute() or '..' in rel.parts or '\\' in info.filename or ':' in info.filename or stat.S_ISLNK(info.external_attr >> 16):
                    raise ValueError(f"{name}: 不安全的归档路径")
            if check or final.exists():
                for info in infos:
                    entry = final / info.filename
                    if not entry.is_file() or entry.is_symlink() or entry.stat().st_size != info.file_size:
                        raise ValueError(f"{name}: 文件数或长度不符 {info.filename}")
                    with archive.open(info) as z, entry.open('rb') as f:
                        while True:
                            a=z.read(1024*1024); b=f.read(1024*1024)
                            if a != b: raise ValueError(f"{name}: 本地文件已改变 {info.filename}")
                            if not a: break
                return "已核对"
            target.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(prefix=".unpack-", dir=target) as stage:
                tmp = Path(stage) / "skill";tmp.mkdir()
                for info in infos:
                    out = tmp / info.filename
                    out.parent.mkdir(parents=True, exist_ok=True)
                    with archive.open(info) as z, out.open("wb") as w: shutil.copyfileobj(z,w)
                    if os.name != "nt" and info.external_attr >> 16 & 0o111:out.chmod(0o755)
                if digest(tmp/"SKILL.md") != skill["entry_sha256"]:
                    raise ValueError(f"{name}: 入口哈希不符")
                tmp.rename(final)
            return "已解包"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dest",type=Path,default=BASE/".deps",help="subskill parent (default .deps inside consulting-ppt)")
    p.add_argument("--check",action="store_true",help="compare all installed files with bundled sources")
    p.add_argument("--only",action="append",help="unpack or check only this skill; repeatable")
    args=p.parse_args()
    records=json.loads((VENDOR/"manifest.json").read_text(encoding="utf-8"))["skills"]
    if args.only:
        if "dashi-ppt" in args.only:p.error("Dashi PPT 只从官方安装：python3 scripts/fetch_external.py --only dashi-ppt")
        if set(args.only)-{r["id"] for r in records}:p.error("不认识的子技能名")
        records=[r for r in records if r["id"] in args.only]
    for r in records:print(f'{r["id"]}\t{unpack(r,args.dest.resolve(),args.check)}')
if __name__=="__main__":
    main()
