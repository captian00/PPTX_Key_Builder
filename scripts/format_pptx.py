"""Làm đẹp file .key.pptx theo config/styles.json (cỡ chữ, màu, font, animation)."""
import argparse
import copy
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt
from common import OUTPUT_DIR, resolve, load_styles, iter_shapes

ap = argparse.ArgumentParser()
ap.add_argument("file", help="File .key.pptx trong pptx-key/")
ap.add_argument("--out", help="Mặc định ghi đè file đầu vào")
a = ap.parse_args()
src = resolve(a.file, OUTPUT_DIR)
styles = load_styles()
prs = Presentation(str(src))


def apply_run(run, st):
    if st.get("font"):
        run.font.name = st["font"]
    if st.get("size"):
        run.font.size = Pt(st["size"])
    if "bold" in st:
        run.font.bold = st["bold"]
    if st.get("color"):
        run.font.color.rgb = RGBColor.from_string(st["color"].lstrip("#").upper())


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
FADE = f"""<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>
<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
{{effects}}
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>
</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>"""

EFFECT = """<p:par><p:cTn id="{i}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="clickEffect">
<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:set><p:cBhvr><p:cTn id="{j}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>
<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>
<p:to><p:strVal val="visible"/></p:to></p:set>
<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{k}" dur="{ms}"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:animEffect>
</p:childTnLst></p:cTn></p:par>"""


def add_fade(slide, shape_ids, ms):
    for old in slide._element.findall(f"{{{P}}}timing"):
        slide._element.remove(old)
    effects, n = "", 5
    for sid in shape_ids:
        effects += EFFECT.format(i=n, j=n + 1, k=n + 2, sid=sid, ms=ms)
        n += 3
    timing = etree.fromstring(FADE.replace("{effects}", effects))
    ext = slide._element.find(f"{{{P}}}extLst")
    if ext is not None:
        ext.addprevious(timing)
    else:
        slide._element.append(timing)


for slide in prs.slides:
    title_id = slide.shapes.title.shape_id if slide.shapes.title is not None else None
    animated = []
    for sh in iter_shapes(slide.shapes):
        if not sh.has_text_frame or not sh.text_frame.text.strip():
            continue
        is_title = sh.shape_id == title_id
        st = styles["title"] if is_title else styles["body"]
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                apply_run(r, st)
        if not is_title:
            animated.append(sh.shape_id)
    anim = styles.get("animation", {})
    if anim.get("enabled") and animated:
        add_fade(slide, animated, anim.get("duration_ms", 500))

out = a.out or str(src)
prs.save(out)
print(f"OK: {out}")
