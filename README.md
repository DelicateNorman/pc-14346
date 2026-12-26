# PC-14346 · Survival across several periodic channels

[Proof and diagram](submission/proof.pdf) · [Source](submission/proof.md) · [Log](log.md) · [Check output](check_output.txt)

For polygons bounded by a stepped polygonal floor and a fully absorbing top edge, the leading survival coefficient can be found from horizontal periodic channels and their connections. In an irrational-angle example, trajectories crossing channels account for five twelfths of the leading tail. The general polygon question is left open.

## Checks

Use Python with assertions enabled. The reference environment used Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1.

~~~sh
python3 -I submission/check.py
OPENBLAS_NUM_THREADS=1 python3 -I submission/replay.py
~~~

The first script checks identities using rational data. The second is a numerical simulation using the polygon edges. Its sample counts can vary with the numerical environment. The proof is independent of these scripts.

To regenerate the PDF, use Pandoc and pdfLaTeX with TikZ installed.

~~~sh
cd submission
pandoc proof.md -s --number-sections -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.
