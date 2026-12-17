import sys, os
from pptx import Presentation
src, out = sys.argv[1], sys.argv[2]
p = Presentation(src); lines=[]
for i, s in enumerate(p.slides, 1):
    lines.append(f"\n=== Slide {i} ===")
    for sh in s.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if t: lines.append(t)
        if getattr(sh, "has_table", False) and sh.has_table:
            for r in sh.table.rows: lines.append(" | ".join(c.text for c in r.cells))
    if s.has_notes_slide:
        n = s.notes_slide.notes_text_frame.text.strip()
        if n: lines.append("[NOTES] " + n)
open(out, "w").write("\n".join(lines))
