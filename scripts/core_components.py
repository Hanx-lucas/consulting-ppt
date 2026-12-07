"""Native PowerPoint components. Geometry arguments are in points. Requires python-pptx."""
import re
from decimal import Decimal as Dec, ROUND_HALF_UP
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import qn
NAVY='153C77'; BLUE='457ED5'; PALE='C1D4EE'; GRAY='F2F2F2'; EDGE='C7CCD2'; INK='29313A'; WHITE='FFFFFF'
def el(tag,**attrs):
 e=OxmlElement(tag)
 for k,v in attrs.items():e.set(k,str(v))
 return e
def clr(c):return RGBColor.from_string(c)
def quiet(sh):
 for k in sh._element.xpath('./p:style/a:effectRef'):k.set('idx','0')
 sp=sh._element.find(qn('p:spPr'))
 if sp is not None and sp.find(qn('a:effectLst')) is None:sp.append(el('a:effectLst'))
 return sh
def brush(sh,c):
 if c:sh.fill.solid();sh.fill.fore_color.rgb=clr(c)
 else:sh.fill.background()
def outline(sh,c=None,width=.8):
 if c:sh.line.color.rgb=clr(c);sh.line.width=Pt(width)
 else:sh.line.fill.background()
def segment(shapes,a,b,c=EDGE,weight=.8,arrow=False):
 s=shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(a[0]),Pt(a[1]),Pt(b[0]),Pt(b[1]));quiet(s);outline(s,c,weight)
 if arrow:s._element.spPr.get_or_add_ln().append(el('a:tailEnd',type='triangle',w='sm',len='sm'))
 return s
def rect(shapes,x,y,w,h,fill=None,stroke=None,weight=.6,oval=False):
 sh=shapes.add_shape(MSO_SHAPE.OVAL if oval else MSO_SHAPE.RECTANGLE,Pt(x),Pt(y),Pt(w),Pt(h));quiet(sh);brush(sh,fill);outline(sh,stroke,weight);return sh
def set_fonts(r,size,color,bold=False):
 r.font.name='Times New Roman';r.font.size=Pt(size);r.font.bold=bold;r.font.color.rgb=clr(color)
 pr=r._r.get_or_add_rPr()
 for code,f in [('a:ea','KaiTi'),('a:cs','Times New Roman')]:
  o=pr.find(qn(code))
  if o is None:o=el(code);pr.append(o)
  o.set('typeface',f)
def textinside(sh,t,size=13,c=INK,bold=False):
 tf=sh.text_frame;tf.clear();tf.word_wrap=False;tf.auto_size=MSO_AUTO_SIZE.NONE
 tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=Pt(0);tf.vertical_anchor=MSO_ANCHOR.MIDDLE
 p=tf.paragraphs[0];p.alignment=PP_ALIGN.CENTER;p.space_before=p.space_after=Pt(0)
 r=p.add_run();r.text=t;set_fonts(r,size,c,bold);return sh
def compare_table(table, header_pt=17,body_pt=13, numeric=False, emphasis=None):
 """Header remains a white borderless band, grid starts with the first data row."""
 for i,row in enumerate(table.rows):
  for j,cell in enumerate(row.cells):
   brush(cell,WHITE if i==0 or i%2==1 else GRAY)
   cell.vertical_anchor=MSO_ANCHOR.MIDDLE;cell.margin_left=cell.margin_right=Pt(6);cell.margin_top=cell.margin_bottom=Pt(3)
   pr=cell._tc.get_or_add_tcPr()
   for nm in ('lnL','lnR','lnT','lnB'):
    for old in list(pr.findall(qn('a:'+nm))):pr.remove(old)
   for nm in reversed(('lnL','lnR','lnT','lnB')):
    bord=el('a:'+nm,w=round(.52*12700),cap='flat',cmpd='sng',algn='ctr')
    if i==0:bord.append(el('a:noFill'))
    else:
     sf=el('a:solidFill');sf.append(el('a:srgbClr',val=EDGE));bord.append(sf);bord.append(el('a:prstDash',val='dash'))
    pr.insert(0,bord)
   for p in cell.text_frame.paragraphs:
    p.alignment=PP_ALIGN.CENTER if (i==0 and j>0) or numeric and j>0 or (not numeric and j>0 and i==1) else PP_ALIGN.LEFT
    p.space_before=p.space_after=Pt(0)
    for r in p.runs:set_fonts(r,header_pt if i==0 else body_pt, NAVY if i==0 or emphasis==(i,j) else INK,i==0 or emphasis==(i,j))
def delta_text(a,b,kind='growth',decimals=1,suffix=''):
 """Return signed relative change. Use the same unit for both inputs, including rates."""
 if kind not in ('growth','relative') or suffix:raise ValueError('Change labels use relative percentages only.')
 a,b=Dec(str(a)),Dec(str(b))
 if not (a.is_finite() and b.is_finite() and a>0):raise ValueError('Choose a positive, finite comparison base and a finite value.')
 v=(b/a-1)*100
 v=v.quantize(Dec(1).scaleb(-decimals),rounding=ROUND_HALF_UP)
 if not v:return '0%'
 return ('+' if v>0 else '−')+format(abs(v),'f')+'%'
def change_bracket(shapes,x1,y1,x2,y2,level,caption,tag_width=56,tag_height=18,font_size=12,name='变化',left_tail=True):
 """Connect the two plotted marks. Supply slide coordinates after layout is final."""
 if not re.fullmatch(r'(?:[+−-][0-9]+(?:\.[0-9]+)?|0(?:\.0+)?)%',caption):raise ValueError('Expected a signed relative percentage or 0%.')
 if not (x2>x1 and level<min(y1,y2)):raise ValueError('Bracket must lie above both endpoints.')
 g=shapes.add_group_shape();g.name='相对变化 · '+name
 if left_tail:segment(g.shapes,(x1,y1),(x1,level),'77818B',.85)
 segment(g.shapes,(x1,level),(x2,level),'77818B',.85)
 segment(g.shapes,(x2,level),(x2,y2),'77818B',.85,True)
 mid=(x1+x2)/2;o=rect(g.shapes,mid-tag_width/2,level-tag_height/2,tag_width,tag_height,NAVY,oval=True)
 o.name='可编辑百分比 · '+name;textinside(o,caption,font_size,WHITE,True)
 return g
def semantic_icon(shapes,name,x,y,size=17,color=BLUE):
 """Original PowerPoint line icons. x/y locate a 24-unit view box. The result is one editable group."""
 g=shapes.add_group_shape();g.name='图标 · '+name
 u=size/24;pen=max(.85,size*.052)
 def l(*pts):
  for a,b in zip(pts,pts[1:]):segment(g.shapes,(x+a[0]*u,y+a[1]*u),(x+b[0]*u,y+b[1]*u),color,pen)
 def r(a,b,w,h):rect(g.shapes,x+a*u,y+b*u,w*u,h*u,None,color,pen)
 def o(a,b,w,h):rect(g.shapes,x+a*u,y+b*u,w*u,h*u,None,color,pen,True)
 if name=='课堂作业':
  l((2,4),(7,3),(12,6),(17,3),(22,4),(22,18),(17,17),(12,20),(7,17),(2,18),(2,4));l((12,6),(12,20))
 elif name=='教研讲授':
  r(3,3,18,13);l((12,16),(12,20));l((7,22),(12,20),(17,22));l((6,12),(10,9),(13,10),(17,6))
 elif name=='基线记录':
  r(4,4,16,17);r(8,2,8,4);l((7,16),(10,12),(13,14),(17,9))
 elif name=='部署培训':
  r(2,3,20,13);l((12,16),(12,20));l((6,22),(12,20),(18,22));l((6,8),(16,8));l((6,11),(12,11))
 elif name=='活跃跟踪':
  r(2,3,20,17);l((4,14),(8,14),(10,8),(13,16),(15,11),(20,11))
 elif name=='持续服务':
  o(4,3,9,9);l((2,20),(3,16),(6,14),(10,14));l((13,16),(16,19),(22,12))
 elif name=='合同续约':
  l((11,21),(4,21),(4,2),(15,2),(19,6),(19,10));l((14,2),(14,7),(19,7));l((7,11),(13,11));l((13,16),(16,19),(22,12))
 elif name=='模型推理':
  r(5,5,14,14);r(9,9,6,6)
  for v in (8,12,16):l((v,2),(v,5));l((v,19),(v,22));l((2,v),(5,v));l((19,v),(22,v))
 elif name=='内容版权':
  l((2,3),(7,2),(11,5),(15,2),(20,3),(20,9));l((2,3),(2,18),(7,17),(11,19));l((11,5),(11,13))
  l((17,10),(22,12),(21,17),(17,21),(13,17),(12,12),(17,10));l((15,15),(17,17),(20,13))
 elif name=='共享服务':
  r(8,2,8,5);r(2,17,7,5);r(15,17,7,5);l((12,7),(12,12));l((5,17),(5,12),(18,12),(18,17))
 else:raise ValueError(name)
 return g
def make_demo(path):
 """Create an optional two-page editable working example; never overwrite an existing deck."""
 from pathlib import Path
 from io import BytesIO
 from pptx import Presentation
 from pptx.chart.data import CategoryChartData
 from pptx.enum.chart import XL_CHART_TYPE,XL_DATA_LABEL_POSITION
 p=Presentation();p.slide_width=Pt(960);p.slide_height=Pt(540)
 def field(s,x,y,w,h,t,sz,c=INK,b=False,align=PP_ALIGN.LEFT):
  ob=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h));textinside(ob,t,sz,c,b);ob.text_frame.paragraphs[0].alignment=align;return ob
 def header(s,title,sub):
  field(s,38,26,880,45,title,27,NAVY,True);field(s,39,72,884,25,sub,14)
  segment(s.shapes,(39,107),(921,107),EDGE,.7)
 s=p.slides.add_slide(p.slide_layouts[6])
 header(s,'服务分档：按对象、任务与验收材料逐项比较','结构演示。将列标题与单元格换为本次项目的实际内容。')
 data=[['','试用服务','标准服务','协同服务'],['适用对象','单一团队','单一机构','多个机构'],['交付任务','限定任务、记录基线','按合同提供日常支持','跨机构协调并分配权限'],['验收材料','样本与试用记录','交付清单、问题关闭记录','权限清单、联合验收记录'],['负责人','项目联络人','交付负责人','各方共同确认的牵头人']]
 sh=s.shapes.add_table(5,4,Pt(39),Pt(131),Pt(881),Pt(304));sh.name='组件 A · 原生比较表'
 for j,v in enumerate([146,245,245,245]):sh.table.columns[j].width=Pt(v)
 for i,row in enumerate(data):
  for j,v in enumerate(row):sh.table.cell(i,j).text=v
 compare_table(sh.table,21,16)
 semantic_icon(s.shapes,'合同续约',43,456,24);field(s,79,452,820,30,'角色或交付物已有明确含义时，可搭配同一组可编辑线性图标。',14)
 s=p.slides.add_slide(p.slide_layouts[6])
 header(s,'收入构成：分项解释每期总额，跨期标出总额变化','演示数据，单位为万元。三个分项互不重叠。百分比按总额计算。')
 cats=['第一年','第二年','第三年'];series=[('基础服务',[40,43,51]),('实施服务',[36,38,43]),('增值服务',[24,17,20])];dat=CategoryChartData();dat.categories=cats
 for name,vals in series:dat.add_series(name,vals)
 sh=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED,Pt(170),Pt(150),Pt(700),Pt(275),dat);sh.name='组件 B · 可编辑堆积柱';ch=sh.chart;ch.has_legend=False;ch.has_title=False
 ch.category_axis.visible=False;ch.value_axis.visible=False;ch.value_axis.minimum_scale=0;ch.value_axis.maximum_scale=130;ch.value_axis.has_major_gridlines=False
 plot=ch.plots[0];plot.gap_width=100;plot.overlap=100
 for idx,sr in enumerate(ch.series):
  brush(sr.format,[NAVY,BLUE,PALE][idx]);sr.format.line.fill.background()
  for pt in sr.points:
   ld=pt.data_label;ld.position=XL_DATA_LABEL_POSITION.CENTER;ld.show_value=True;ld.font.name='Times New Roman';ld.font.size=Pt(14);ld.font.bold=True;ld.font.color.rgb=clr(WHITE if idx<2 else INK)
 # Inner plot coordinates shared with the native change annotations.
 pa=ch._element.xpath('.//c:plotArea')[0];lay=pa.find(qn('c:layout'))
 if lay is None:lay=el('c:layout');pa.insert(0,lay)
 for c in list(lay):lay.remove(c)
 ml=el('c:manualLayout');lay.append(ml)
 for tag,v in [('layoutTarget','inner'),('xMode','edge'),('yMode','edge'),('x','0.005'),('y','0.005'),('w','0.99'),('h','0.99')]:ml.append(el('c:'+tag,val=v))
 total=[sum(a[1][i] for a in series) for i in range(3)];px,py,pw,ph=173.5,151.375,693,272.25
 cx=[px+pw*(i+.5)/3 for i in range(3)];tops=[py+ph*(1-t/130) for t in total]
 for j,(nm,_) in enumerate(series):
  rect(s.shapes,44,237+43*j,12,12,[NAVY,BLUE,PALE][j]);field(s,66,230+43*j,104,24,nm,14)
 for i in range(3):field(s,cx[i]-54,433,108,27,cats[i],15,NAVY,True,PP_ALIGN.CENTER)
 for i in (1,2):
  lvl=min(tops[i-1],tops[i])-23
  change_bracket(s.shapes,cx[i-1]+3,tops[i-1]-3,cx[i]-3,tops[i]-3,lvl,delta_text(total[i-1],total[i]),69,23,14,name=cats[i]+'总额变化')
 field(s,40,477,880,24,'数据更新后，按各期总额重算椭圆内的百分比，并将引线移到新柱顶。',13)
 dest=Path(path)
 if dest.suffix.lower()!='.pptx':raise ValueError('Choose a .pptx output name.')
 buf=BytesIO();p.save(buf)
 with dest.open('xb') as f:f.write(buf.getvalue())
if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--demo',required=True,metavar='NEW.pptx',help='另存两页可编辑组件示例');make_demo(ap.parse_args().demo)
