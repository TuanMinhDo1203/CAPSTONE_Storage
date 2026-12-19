"""Slide figures; E6 exact value transcribed from the completed Marimo results.json."""
import csv
import json
from pathlib import Path
import matplotlib.pyplot as plt

here = Path(__file__).resolve().parent
out = here.parents[1]
scores = json.loads((out/"lod_e5_pix2next_full_20261207/results.json").read_text())["scores"]
refs = out.parent/"results/consolidated/01_lod_e0_e4_references.csv"
e3 = next(r for r in csv.DictReader(refs.open()) if r["experiment"]=="E3")
mono = 100*scores["mono_gamma_clahe"]["ap50_95"]
e6 = 100*.5003702134800315

def chart(name, labels, scores, colors, title, subtitle, limit, groups=None):
    fig, ax = plt.subplots(figsize=(10.2, 5.0))
    fig.subplots_adjust(left=.30, right=.95, top=.78, bottom=.15)
    bars = ax.barh(labels, scores, color=colors, height=.66)
    ax.invert_yaxis()
    ax.set_xlim(0,limit)
    ax.set_xlabel("AP50–95 (%)", fontsize=13)
    ax.tick_params(axis="both",labelsize=12, length=0)
    ax.set_axisbelow(True)
    ax.grid(axis="x",color="#E0E6EB")
    ax.bar_label(bars,labels=[f"{v:.2f}%" for v in scores],padding=5,fontsize=12)
    fig.text(.06,.92,title,fontsize=20,weight="bold")
    fig.text(.06,.855,subtitle,fontsize=11)
    if groups:
        for i in groups: ax.axhline(i,color="#C4CCD4",lw=.7)
    for ext in ("png","svg","pdf"):
        fig.savefig(here/f"{name}.{ext}",dpi=300)
    plt.close(fig)

with plt.style.context(Path.home()/".agents/skills/ben-scientific-figure/assets/ben-paper.mplstyle"):
    keys = ["E1_raw","gray","gamma","clahe","mono_gamma_clahe","RANUS_dark","IDD-AW_dark"]
    chart("slide_1_frozen_dark",["Raw dark (E1)","Grayscale","Gamma","CLAHE","Mono proxy (E5)",
          "Pix2Next RANUS","Pix2Next IDD-AW"],[100*scores[k]["ap50_95"] for k in keys],
          ["#59636F"]+["#A85E20"]*3+["#087F73"]+["#34669C"]*2,
          "What helps a frozen detector on dark RGB?",
          "LOD Test-400 · Same frozen YOLO11n · Dark inputs only",40,[.5,4.5])
    chart("slide_2_e6_adaptation",["E5 · Mono / frozen","E6 · Mono / retrained","E3 · Raw dark / retrained"],
          [mono,e6,100*float(e3["map50_95"])],["#59636F","#087F73","#34669C"],
          "Does detector adaptation help on the same proxy?",
          "LOD Test-400 · E5 → E6: +16.48 percentage points · E3 is the raw-dark reference",60)
