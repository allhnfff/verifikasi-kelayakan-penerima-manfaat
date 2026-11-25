import sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
src,dst=sys.argv[1:3]
d=Document(src)
for s in d.sections:
    s.page_width=Cm(21); s.page_height=Cm(29.7)
    s.left_margin=s.right_margin=Cm(2.0); s.top_margin=s.bottom_margin=Cm(2.0)
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr()
    for e in tcPr.findall(qn('w:shd')): tcPr.remove(e)
    sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),hexc); tcPr.append(sh)
for t in d.tables:
    tblPr=t._tbl.tblPr
    for e in tblPr.findall(qn('w:tblBorders')): tblPr.remove(e)
    b=OxmlElement('w:tblBorders')
    for k in ('top','left','bottom','right','insideH','insideV'):
        e=OxmlElement('w:'+k); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:space'),'0'); e.set(qn('w:color'),'A9B3C9'); b.append(e)
    tblPr.append(b)
    for e in tblPr.findall(qn('w:tblW')): tblPr.remove(e)
    w=OxmlElement('w:tblW'); w.set(qn('w:w'),'5000'); w.set(qn('w:type'),'pct'); tblPr.append(w)
    lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'autofit'); tblPr.append(lay)
    cm=OxmlElement('w:tblCellMar')
    for k in ('top','bottom'):
        e=OxmlElement('w:'+k); e.set(qn('w:w'),'50'); e.set(qn('w:type'),'dxa'); cm.append(e)
    for k in ('left','right'):
        e=OxmlElement('w:'+k); e.set(qn('w:w'),'90'); e.set(qn('w:type'),'dxa'); cm.append(e)
    tblPr.append(cm)
    for ri,row in enumerate(t.rows):
        trPr=row._tr.get_or_add_trPr()
        cs=OxmlElement('w:cantSplit'); trPr.append(cs)
        if ri==0:
            th=OxmlElement('w:tblHeader'); trPr.append(th)
        for c in row.cells:
            if ri==0: shade(c,'0A2A6B')
            elif ri%2==0: shade(c,'F3F6FC')
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(2); p.paragraph_format.space_before=Pt(2)
                for r in p.runs:
                    r.font.size=Pt(9.5)
                    if ri==0: r.font.bold=True; r.font.color.rgb=RGBColor(255,255,255)
# header table: first table has header row "Item/Isi" fine
for p in d.paragraphs:
    t=p.text.strip()
    if t in ('Mockup','Acceptance criteria') or t.startswith('Test Scenario ringkas') or p._p.xpath('.//w:drawing'):
        p.paragraph_format.keep_with_next=True
# updateFields
st=d.settings.element
u=OxmlElement('w:updateFields'); u.set(qn('w:val'),'true'); st.append(u)
d.save(dst)
