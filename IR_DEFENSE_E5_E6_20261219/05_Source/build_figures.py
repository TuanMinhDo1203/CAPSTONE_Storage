from pathlib import Path
import json
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
E5=json.loads((ROOT/"output/lod_e5_pix2next_full_20261207/results.json").read_text())["scores"]
FIG=ROOT/"output/lod_e5_monochrome_20261207"
GROUPS=[
 [("E1_raw","E1: Raw dark"),("gray","Grayscale"),("gamma","Gamma"),("clahe","CLAHE"),
  ("mono_gamma_clahe","E5: Mono proxy"),("RANUS_dark","Pix2Next RANUS"),("IDD-AW_dark","Pix2Next IDD-AW")],
 [("E0_bright","E0: Original bright"),("RANUS_bright","Pix2Next RANUS"),("IDD-AW_bright","Pix2Next IDD-AW")]
]
with plt.style.context(Path.home()/".agents/skills/ben-scientific-figure/assets/ben-paper.mplstyle"):
    fig,axes=plt.subplots(2,1,figsize=(7.1,5.3),height_ratios=[7,3],layout="constrained")
    for ax,group,title in zip(axes,GROUPS,("(a) Dark inputs","(b) Bright inputs — privileged controls")):
        values=[100*E5[key]["ap50_95"] for key,_ in group]
        bars=ax.barh([label for _,label in group],values,color=[
            "#087F73" if key=="mono_gamma_clahe" else "#34669C" if "RANUS" in key or "IDD" in key else "#59636F"
            for key,_ in group])
        ax.bar_label(bars,fmt="%.2f",padding=4)
        ax.invert_yaxis(); ax.set_xlim(0,65); ax.set_title(title,loc="left")
        ax.set_xlabel("AP50–95 (%)"); ax.set_axisbelow(True); ax.grid(axis="x",alpha=.5)
    for ext in ("pdf","svg","png"):
        fig.savefig(HERE/f"e5_ap.{ext}",dpi=300)
    plt.close(fig)

    fig,axs=plt.subplots(2,2,figsize=(7.1,7.4),layout="constrained")
    for ax,(file,title) in zip(axs.flat,[
        ("pix2next_lod_0003_large.jpg","(a) LOD 0003"),
        ("pix2next_lod_0019_large.jpg","(b) LOD 0019"),
        ("pix2next_lod_0021_large.jpg","(c) LOD 0021"),
        ("ishizu_style_pilot.jpg","(d) Ishizu-style mask failure case")]):
        ax.imshow(plt.imread(FIG/file)); ax.set_title(title,loc="left");ax.axis("off")
    fig.savefig(HERE/"pilot_gallery.png",dpi=300)
    plt.close(fig)

def esc(s):
    return s.replace("_",r"\_").replace("&",r"\&")

def row(k,label):
    v=E5[k]
    fields=[esc(label)]+[f"{v[key]*100:.2f}" for key in ("ap50_95","ap50","precision","recall")]
    fields += [f"{v[key]['median_ms']:.2f}" for key in ("preprocessing","end_to_end")]
    return " & ".join(fields)+chr(92)*2

for n,g in zip(("dark","bright"),GROUPS):
    (HERE/f"{n}_rows.tex").write_text("\n".join(row(k,label) for k,label in g)+"\n"+r"\bottomrule"+"\n")
