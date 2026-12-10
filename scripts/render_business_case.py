from pathlib import Path
import re, html
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
for name,file in [('Arial','arial.ttf'),('Arial-Bold','arialbd.ttf'),('Arial-Italic','ariali.ttf'),('Arial-BoldItalic','arialbi.ttf')]:
 pdfmetrics.registerFont(TTFont(name,'C:/Windows/Fonts/'+file))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-BoldItalic')
styles={
 'body':ParagraphStyle('body',fontName='Arial',fontSize=10,leading=12,spaceAfter=5),
 'title':ParagraphStyle('title',fontName='Arial-Bold',fontSize=17,leading=20,spaceAfter=6,textColor=colors.HexColor('#16334b')),
 'heading':ParagraphStyle('heading',fontName='Arial-Bold',fontSize=11,leading=13,spaceBefore=7,spaceAfter=4,keepWithNext=True,textColor=colors.HexColor('#16334b')),
 'cell':ParagraphStyle('cell',fontName='Arial',fontSize=9,leading=10.6),
}
def inline(s):
 s=s.replace('—',' - ').replace('–','-')
 s=html.escape(s)
 s=re.sub(r'\[([^]]+)\]\(([^)]+)\)',lambda m:'<link href="../../docs/'+m[2]+'" color="#285f83">'+m[1]+'</link>',s)
 return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
text=(ROOT/'docs/business_case.md').read_text(encoding='utf-8-sig')
lines=text.splitlines(); story=[]; i=0
while i<len(lines):
 line=lines[i].strip(); i+=1
 if not line: continue
 if line.startswith('<div'): story.append(PageBreak()); continue
 if line.startswith('|'):
  rows=[line]
  while i<len(lines) and lines[i].strip().startswith('|'):rows.append(lines[i].strip());i+=1
  cells=[[c.strip() for c in r.strip('|').split('|')] for r in rows]
  cells=[r for r in cells if not all(re.fullmatch(r'[:\- ]+',c) for c in r)]
  n=len(cells[0]); width=523.28
  if n==5: widths=[140,28,28,32,295.28]
  elif n==4: widths=[205,110,110,98.28]
  elif n==3: widths=[265,129.14,129.14]
  else: widths=[185,338.28] if cells[0][0].startswith('Scope') else [285,238.28]
  content=[[Paragraph(inline(('**'+c+'**') if ri==0 else c),styles['cell']) for c in row] for ri,row in enumerate(cells)]
  table=Table(content,colWidths=widths,repeatRows=1,hAlign='LEFT',spaceAfter=6)
  table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8eff4')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),('LINEBELOW',(0,0),(-1,0),.5,colors.HexColor('#a9b8c5')),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#dce2e7'))]))
  story.append(table);continue
 if line.startswith('# '): kind='title';line=line[2:]
 elif line.startswith('## '):kind='heading';line=line[3:]
 else:kind='body'
 if line.startswith('- '):line='• '+line[2:]
 story.append(Paragraph(inline(line),styles[kind]))
def footer(c,doc):
 c.setFont('Arial',8);c.setFillColor(colors.HexColor('#526675'))
 c.drawString(36,23,'Football decision support | Business case | 10 December 2026')
 c.drawRightString(559.28,23,str(doc.page))
out=ROOT/'output/pdf/business_case.pdf'
out.parent.mkdir(parents=True,exist_ok=True)
doc=SimpleDocTemplate(str(out),pagesize=(595.28,841.89),leftMargin=36,rightMargin=36,topMargin=32,bottomMargin=37,title='Business case: football decision support',author='Jonathan Garcia Vega')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
r=PdfReader(out)
print('Pages:',len(r.pages))
for i,p in enumerate(r.pages):
 t=p.extract_text();print(i+1,len(t.split()),t[:70],t[-100:])
