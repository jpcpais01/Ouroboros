import matplotlib as mpl
TEAL="#0F766E"; TEAL_L="#99D5CF"; TEAL_XL="#E3F4F1"; SLATE="#334155"; GREY="#94A3B8"; AMBER="#B45309"; INK="#0F172A"
def setup():
    from matplotlib import font_manager as fm
    fams=[f.name for f in fm.fontManager.ttflist]
    fam="Inter" if "Inter" in fams else "DejaVu Sans"
    mpl.rcParams.update({
     "font.family":fam,"font.size":9,"axes.titlesize":10,"axes.labelsize":9.5,"axes.edgecolor":SLATE,"axes.linewidth":0.8,
     "axes.labelcolor":INK,"xtick.color":SLATE,"ytick.color":SLATE,"text.color":INK,"figure.facecolor":"white","axes.facecolor":"white",
     "savefig.facecolor":"white","svg.fonttype":"path","axes.spines.top":False,"axes.spines.right":False,"legend.frameon":False,
     "xtick.major.size":3,"ytick.major.size":3,"mathtext.fontset":"dejavusans"})
