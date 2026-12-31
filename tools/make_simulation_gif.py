#!/usr/bin/env python3
"""Regenerate the animated simulation figure from the committed run data."""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
ROOT=pathlib.Path(__file__).resolve().parent.parent
plt.rcParams.update({"figure.facecolor":"#111318","axes.facecolor":"#111318","text.color":"#f2f2f2","axes.edgecolor":"#555","axes.labelcolor":"#f2f2f2","xtick.color":"#bbb","ytick.color":"#bbb","font.size":10})
RED="#e63946"; TEAL="#2ec4b6"; AMBER="#f4a261"; SKY="#6cb4ee"
def save(fig,update,frames,out,fps=12):
    anim=FuncAnimation(fig,update,frames=frames,interval=1000//fps)
    out.parent.mkdir(parents=True,exist_ok=True)
    anim.save(out,writer=PillowWriter(fps=fps)); print("wrote",out)
def idx(n,frames): return max(2,int(n*(frames+1)/FRAMES))
FRAMES=44

import csv,subprocess,sys,tempfile
with tempfile.TemporaryDirectory() as td:
    subprocess.run([sys.executable,str(ROOT/"run_step_test.py"),"--backend","simulation","--out",td],check=True,capture_output=True,text=True)
    rows=list(csv.DictReader(open(pathlib.Path(td)/"samples.csv")))
print("sample columns",list(rows[0]))
keys=list(rows[0])
def col(*names):
    for n in names:
        if n in rows[0]: return [float(r[n]) for r in rows]
    raise KeyError(names)
t=col("time_s","t_s","sample","index") if any(k in rows[0] for k in ("time_s","t_s")) else list(range(len(rows)))
speed=col("current_a"); eff=col("temp_c")
fig,(a1,a2)=plt.subplots(2,1,sharex=True,figsize=(8,3.8))
fig.suptitle("Motor test rig simulation step test: current and temperature")
for ax in (a1,a2): ax.grid(alpha=.25)
a1.set(ylabel="current (A)",xlim=(min(t),max(t)),ylim=(0,max(speed)*1.1))
a2.set(xlabel="time (s)",ylabel="temperature (C)",ylim=(20,max(eff)*1.15))
l1,=a1.plot([],[],color=RED,lw=2); l2,=a2.plot([],[],color=TEAL,lw=2)
def update(f):
    i=idx(len(t),f); l1.set_data(t[:i],speed[:i]); l2.set_data(t[:i],eff[:i]); return l1,l2
save(fig,update,FRAMES,ROOT/"reports/simulation.gif")
