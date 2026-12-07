#!/usr/bin/env python3
"""Copy selected native slides into a new draft without overwriting the source."""
import argparse
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets' / 'private-references'
NATIVE = ASSETS / '主模板_配色、排版、组件与图标范例.pptx'
PHOENIX = ASSETS / '副模板_凤凰传媒案例（百分比标注版）.pptx'
LABELS = ('双指标与目标', '运营模式与角色', '两组偏好比较', '总量与构成',
          '关键指标与组合', '规则与职责对照', '机会定位', '策略矩阵与行动',
          '前后变化与影响', '预测与同业基准')

def title(slide):
    ph = slide.shapes.title
    if ph is not None and ph.has_text_frame and ph.text.strip():
        return ph.text.strip().replace('\n', ' ')
    def walk(shapes):
        for shape in shapes:
            if hasattr(shape, 'shapes'):
                yield from walk(shape.shapes)
            if shape.has_text_frame and shape.text.strip():
                yield shape.text.strip().replace('\n', ' ')
    texts = list(walk(slide.shapes))
    return next((t for t in texts if '：' in t and not t.startswith(('资料来源','来源','团队名称'))),
                texts[0] if texts else '无文本标题')[:100]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', choices=('primary','secondary','auto','local','phoenix','public'),default='auto',
                   help='默认 primary 为十页主模板，secondary 为十九页凤凰传媒副模板。公开模式使用自备文件。')
    p.add_argument('--template', type=Path, help='本次项目提供的可编辑模板')
    p.add_argument('--list', action='store_true', help='列出所选文件的页号')
    p.add_argument('--pages', type=int,nargs='+', help='按需要的页序指定页号')
    p.add_argument('--out', type=Path, help='尚不存在的新 PPTX 文件')
    a=p.parse_args()
    if a.template and a.source in ('primary','secondary','local','phoenix'):
        p.error('--template 与指定的本机来源不能同时使用。')
    source=a.template.expanduser() if a.template else (PHOENIX if a.source in ('secondary','phoenix') else NATIVE)
    if a.source=='public' and (not a.template or source.resolve() in (NATIVE.resolve(),PHOENIX.resolve())):
        p.error('公开模式请用 --template 指定用于公开项目的自备模板；也可按 references/chart-layouts.md 直接制稿。')
    if not source.is_file() or source.suffix.lower()!='.pptx':
        p.error('未找到所选 PPTX。请用 --template 指定本次项目的文件，或按 references/chart-layouts.md 直接制稿。')
    if not a.pages and not a.list: p.error('请指定 --list 或 --pages。')
    try:
        from pptx import Presentation
    except ImportError:
        if a.list and not a.pages and a.out is None and source.resolve()==NATIVE.resolve():
            print(source); print('\n'.join(f'{i:02d}  {label}' for i,label in enumerate(LABELS,1)));return
        p.error('读取或取页需要 python-pptx，也可在 PowerPoint 中另存工作副本。')
    deck=Presentation(source); count=len(deck.slides)
    labels=LABELS if source.resolve()==NATIVE.resolve() and count==len(LABELS) else None
    print('来源', source)
    if a.list:
        for i,sl in enumerate(deck.slides,1):print(f'{i:02d}  {labels[i-1] if labels else title(sl)}')
        if not a.pages and a.out is None:return
    if not a.pages or a.out is None or a.out.suffix.lower()!='.pptx':p.error('取页需要 --pages 和 --out 新文件.pptx。')
    if len(a.pages)!=len(set(a.pages)) or any(n<1 or n>count for n in a.pages):p.error(f'请选择 1 至 {count} 的不同页号。')
    if a.out.exists() or not a.out.parent.is_dir() or a.out.resolve() in (source.resolve(),NATIVE.resolve(),PHOENIX.resolve()):p.error('请指定已存在目录中的新文件名；不会覆盖原件。')
    nodes=deck.slides._sldIdLst; old=list(nodes)
    for n,row in enumerate(old,1):
        nodes.remove(row)
        if n not in a.pages:deck.part.drop_rel(row.rId)
    for n in a.pages:nodes.append(old[n-1])
    buf=BytesIO();deck.save(buf);buf.seek(0)
    if len(Presentation(buf).slides)!=len(a.pages):p.error('输出页数核验失败。')
    try:
        with a.out.open('xb') as dest:dest.write(buf.getvalue())
    except FileExistsError:p.error('输出文件已存在，未覆盖。')
    print('已写入',a.out,'；对应原页',', '.join(map(str,a.pages)))
    print('交付前请更新示例内容、图表数据、独立标签、批注及来源。')

if __name__=='__main__':main()
