# Supplementary materials

These files support the report (`report/report.tex`). The report is the record: nothing here is
needed to follow it, and nothing here is claimed beyond what the report claims.

| Path | Contents |
|------|----------|
| `SUMMARY.md` | A short summary: the result (Part I, the proof; Part II, the results around it; Appendix D), how each claim is supported, what is known and what was done here, likely questions with answers. |
| `proof/zeta3.md` | The proof in plain text with Unicode mathematics; the report's Part I was first typeset from it. It keeps the wording and the section numbering of an earlier state of Part I and of the old §11 (its §11.4–§11.5 are the report's §12, its §11.6 is §13), and some statements that the shortened report no longer contains; it has nothing of the report's §14–§16, and its Lean summary predates most of the 206 declarations now checked. Where the two differ, the report holds. |
| `check/` | Scripts that recompute every numbered identity and, except where the report's Appendix C says otherwise, every number of the report, with the output of the last run (the checks of the application of §16 are in `check/application/`): `identities_check.py` (101 checks) and `numbers_check.py` for Part I and §12; `direct_check.py` for Appendix D; `zeta2/` for §13; `research/check_lucas_section.py` and `research/check_br_section.py` for §15 and §16; `prior/` for the comparisons with the literature, one script per source. A few scripts check statements that are no longer in the report (listed in `claims.md`). |
| `ball-series/` | The package of the report's §14 (denominators from one congruence): `result.md` (the result as the research loop completed it, its status, and the record of the two literature searches with the sources they opened), `guide.md`, `check_ball_series.py` and its output `check_ball_series.out` (the "blocks" cited in the report's Appendix C). |
| `claims.md` | One line per claim with its status and evidence, following the report's status table (Appendix C) row by row; a short section lists the statements removed when the report was shortened. |
| `changes.md` | Every edit made to the text, with the reader's question that motivated it and who checked it; rows marked "report only" (among them all of rounds 9 to 11) are changes to the report that were not carried into the plain text. |
| `questions.md` | Every question asked by a test reader (an AI session given only the text and a reader's profile), and whether a later, fresh reader still asked it. |
| `STEPS.md` | One entry per step of the proof: the reason the text gives for it, how it was checked, what readers said. |
| `refs/` | One note per source opened: the exact citation, the passages quoted and the statements compared with the text; it includes the notes of the research loop on the sources of §14–§16 and the records of its searches, and the record of the third search for §14–§16 (`prior-art-nov15-part2.md`, the report's §18.1). |
| `ai-log.md` | Log of AI use, round by round. |

This material was written with AI tools; see the report's section on AI use.
