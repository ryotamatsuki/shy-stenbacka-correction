# Supplement • Competition and outsourcing
Ryota Matsuki | Review of Industrial Organization | verification supplement

The proofs are in Appendices A and B of the manuscript. No external data are required. Run from the expanded Replication.zip root with Python 3.12 and GNU Make.

    python3 -m pip install -r requirements.txt
    make verify-python
    make paper
    make submission-qa
    lake update
    lake exe cache get
    lake build

The PDF tasks need TeX Live, latexmk, BibTeX, amsmath, booktabs, caption, hyperref and TikZ. Formal checks need elan and network access for the pinned Lean and mathlib versions. The archive does not vendor dependencies. Historical audit files retain their original verdicts. Their release assessments do not apply to this revision.

| Manuscript question | Reproduction | Expected result |
|---|---|---|
| Symmetric sourcing | code/stage01_verify.py | Negative derivative off the cap for N greater than one |
| Quantity participation and equilibrium | code/stage04a_independent_verify.py and code/rio_duopoly_check.py | 495 exact parameter cases in the latter, including threshold equalities |
| Fig. 1 | code/stage10_generate_figure.py | Common action 10/17 and both orderings of 1 and 0 |
| Two active firms | code/independent_audit_repair_verify.py | At cap 3/4 the smaller asymmetric action is 5/14 |
| Selection | code/stage07_welfare_verify.py | At the figure parameters welfare is 20/17 or 3/2 |
| Appendix B | code/stage04_hotelling_refinement_verify.py | Auxiliary price restriction, deviation gain 1/90 |

Finite calculations test the analytic arguments. The proof assistant covers only selected identities and inequalities. See audit/stage075a_formal_statement_fidelity.md. Never infer equilibrium selection from these checks.
