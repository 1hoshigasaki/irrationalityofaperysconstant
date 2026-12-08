# Mathathon 2026, Round 1: ζ(3) is irrational, an elementary proof with a reason for every step

This ZIP file is the submission. Everything that is to be judged is in the report; the other
items support it.

| Item | Where | Notes |
|------|-------|-------|
| Report | `report/report.tex`, `report/report.pdf` | One self-contained LaTeX file (no `\input`, no `.bib`) and the PDF compiled from it with `pdflatex` (three passes); 68 pages. Part I (§2–§10, with §11 on the certificate) is the proof; Part II (§12–§16) contains results around it; §17 says how each claim is supported and Appendix C gives the status of each claim; Appendix D derives the recurrence from a single identity (not used in the proof).; Appendix E records the stages of the work and its checks |
| Slides | `slides/slides.pdf` | The slides of the presentation, made by the team (PDF). Everything on them is in the report. |
| Supplementary materials | `supplementary/` | Index: `supplementary/README.md`. It includes the check scripts (`supplementary/check/`), the package of the report's §14 (`supplementary/ball-series/`) and the notes on the sources (`supplementary/refs/`). |
| Lean project | `lean/` (present only if it passes the check), a copy of the Lean repository named in the report's title block (same files, at the commit given there) | Lean v4.35.0, Mathlib v4.35.0. Build: `cd lean && lake exe cache get && lake build`. `lean/CLAIMED.txt` lists the 206 declarations that the check covers; the report's Appendix B prints the 35 it relies on. `LEAN_DIR=lean LEAN_LIB=Zeta3 python3 scripts/lean_check.py` builds the project, scans it for `sorry`, `native_decide`, `admit` and `axiom`, and prints the axioms of each listed declaration; its last output is `lean/lean_check.out`. |

To recompute the identities and numbers of Part I and §12: Python 3.12 with `sympy` and `mpmath`, then
`python supplementary/check/identities_check.py` (101 checks; the output of the last run is
`supplementary/check/identities_check.out`). The other parts have their own scripts, named in the
report's Appendix C: `supplementary/check/zeta2/` (§13), `supplementary/ball-series/check_ball_series.py`
(§14), `supplementary/check/research/` (§15, §16), `supplementary/check/direct_check.py` (Appendix D) and `supplementary/check/prior/` (comparisons with the
literature), each with the output of its last run.
