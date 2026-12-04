#!/usr/bin/env python3
"""Install link-only dependencies into the user's local environment from their pinned author repositories."""
import argparse, hashlib, json, shutil, subprocess, tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dest',type=Path,default=ROOT/'.deps')
    p.add_argument('--check',action='store_true',help='offline check of the installed upstream skill entry and version record')
    p.add_argument('--only',choices=['dashi-ppt'],default='dashi-ppt')
    a=p.parse_args()
    record=next(r for r in json.loads((ROOT/'vendor/manifest.json').read_text(encoding='utf-8'))['external'] if r['id']==a.only)
    name=record['id'];commit=record['version'];url=record['upstream']
    final=a.dest.resolve()/name;entry=final/'SKILL.md'
    def check():
        stamp=final/'UPSTREAM-REVISION.txt'
        if not entry.is_file() or entry.is_symlink() or digest(entry)!=record['entry_sha256'] or not stamp.is_file() or stamp.read_text(encoding='utf-8').strip()!=commit:
            raise SystemExit(f'{name}：目录缺失、来自其他安装方式或版本不同；请检查 {final}。不会覆盖既有文件。')
        print(f'{name}：已核对官方版本记录及技能入口 {commit[:12]}')
    if a.check or final.exists():
        check();return
    if shutil.which('git') is None:raise SystemExit('需要 Git。也可按 vendor/README.md 使用作者的官方安装命令。')
    final.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.official-',dir=final.parent) as td:
        repo=Path(td)/'repo';stage=Path(td)/'skill'
        subprocess.run(['git','init','-q',str(repo)],check=True)
        git=['git','-C',str(repo)]
        subprocess.run(git+['fetch','--quiet','--no-tags','--depth=1',url,commit],check=True)
        subprocess.run(git+['checkout','--quiet','--detach','FETCH_HEAD'],check=True)
        if subprocess.check_output(git+['rev-parse','HEAD'],text=True).strip()!=commit:raise SystemExit('上游提交号不符')
        src=repo/record['source_path']
        if any(f.is_symlink() for f in src.rglob('*')):raise SystemExit('上游文件含未处理的符号链接')
        if digest(src/'SKILL.md')!=record['entry_sha256']:raise SystemExit('上游技能入口校验不符')
        shutil.copytree(src,stage)
        shutil.copy2(repo/'LICENSE',stage/'LICENSE');shutil.copy2(repo/'README.md',stage/'UPSTREAM-README.md')
        (stage/'UPSTREAM-REVISION.txt').write_text(commit+'\n',encoding='utf-8')
        stage.rename(final)
    print(f'已从 {url} 安装 {name} 到 {final}。依赖没有写入仓库发布文件。')
if __name__=='__main__':main()
