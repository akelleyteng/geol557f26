"""Writes GEOL557A_Final_ColoradoRiver_WaterStress_v6.ipynb from the edited report text.

The report prose lives in scripts/report_v6.md (exported from the editable Claude Doc). The code cells are the v4 cells
(scripts/notebook_v6_code_cells.json). Each code cell is placed where its first table or figure sits in the report;
the report's static copies of those tables and the figure placeholders are dropped, because the code draws them.
Run from final_project_solo/:  python scripts/make_notebook_v6.py
"""
import json, re
import nbformat as nbf

md = open("scripts/report_v6.md").read()
codes = json.load(open("scripts/notebook_v6_code_cells.json"))

# Which report element each code cell draws first (T = table, F = figure); cells with none are anchored to text.
OWNS = {2: ["F1"], 3: ["T1"], 6: ["T2"], 7: ["F2"], 8: ["T3"], 9: ["F3"], 10: ["T4"], 11: ["T5"], 12: ["F4"],
        13: ["F5", "T6"], 14: ["T7"], 15: ["T8"], 16: ["F6"], 18: ["T9"], 19: ["T10"], 20: ["F7"], 21: ["T11", "F8"], 22: ["T12"]}
ANCHOR_AFTER = {0: "The notebook downloads a processed bundle", 1: "**Import.**"}
ANCHOR_BEFORE = {4: "### 2.3 Statistics", 5: "## 3. Results", 17: "The Lower Basin groundwater loss sits in a separate budget"}
owner = {el: k for k, els in OWNS.items() for el in els}

blocks = md.strip().split("\n\n")
cells, buf, done = [], [], set()

def flush():
    if buf:
        cells.append(nbf.v4.new_markdown_cell("\n\n".join(buf)))
        buf.clear()

def emit_through(k):
    flush()
    for i in range(k + 1):
        if i not in done:
            cells.append(nbf.v4.new_code_cell(codes[i]))
            done.add(i)

skip_tables = False
for b in blocks:
    s = b.strip()
    for k, pre in ANCHOR_BEFORE.items():
        if s.startswith(pre) and k not in done:
            emit_through(k)
    m_t = re.match(r"\*\*Table (\d+)\.", s)
    m_f = re.match(r"\[image: Figure (\d+)", s)
    if s.startswith("|") and skip_tables:
        continue                                   # static copy of a table the code draws
    skip_tables = False
    if m_t and "T" + m_t.group(1) in owner:
        emit_through(owner["T" + m_t.group(1)]); skip_tables = True; continue
    if m_f:
        emit_through(owner["F" + m_f.group(1)]); continue
    if re.match(r"\*Figure \d+\.", s):
        continue                                   # each figure carries its own title
    buf.append(b)
    for k, pre in ANCHOR_AFTER.items():
        if s.startswith(pre):
            emit_through(k)
flush()
assert done == set(range(len(codes))), sorted(set(range(len(codes))) - done)

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"},
                  "colab": {"provenance": []}}
nbf.write(nb, "GEOL557A_Final_ColoradoRiver_WaterStress_v6.ipynb")
print(len(cells), "cells written")
