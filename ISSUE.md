Title: DEMO-T001: Fix boundary scores in letter_grade

## Goal
A score of exactly 90 should be an A, 75 a B, 60 a C and 40 a D, as the README table says.
Right now `letter_grade(90)` returns "B".

## Steps
1. Read `grades.py` and the grade table in `README.md`.
2. Fix `letter_grade` so the boundary scores get the right grade.
3. Add `test_grades.py` with tests for every boundary (90, 75, 60, 40), one normal score, and an invalid score.
4. Run `python3 -m unittest -v`.

## Done when
- [ ] `letter_grade(90) == "A"`, `75 -> "B"`, `60 -> "C"`, `40 -> "D"`, `39 -> "F"`
- [ ] `letter_grade(101)` raises `ValueError`
- [ ] `python3 -m unittest -v` runs at least 6 tests and all pass

## Submission checklist
- [ ] Branch named `DEMO-T001`
- [ ] PR title starts with `DEMO-T001:`
- [ ] PR body contains `Resolves #1`
- [ ] Base repository is the organisation repo, not anything else
