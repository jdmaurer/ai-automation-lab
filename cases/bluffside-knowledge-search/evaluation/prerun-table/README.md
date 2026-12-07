# Pre-run table (proved on run 1, 12/7/26)

Replaces the read-through pre-run check. A script makes one row per must-have piece (and per must-not) for every case, with the full text of the sections the search returns; a separate Claude that has not seen the build or any results fills in section_with_it, instruction_asking, pulls_against, prediction, why; check_table.py refuses to pass while any cell is blank.

Proof on run 1 (filled blind, then compared with the 14 real fails): caught 11 of 14, including K06 and P02 (the old read-through caught 7, and missed both). Missed: H4 (the AI ignored a rule it had; no pre-run check can catch that), F01 and N2 (a general-rule question worded like a personal-records question; the old read-through had caught N2). False alarms: 10 cases flagged that passed.

Files: make_table.py (builds the blank table and the packet), check_table.py, how-the-assistant-works.md (pipeline facts given to the checker), prerun-table-filled.csv (the run 1 proof).
Run: python3 make_table.py <case folder> <results csv with found_detail> <out folder>

## Instructions v4 tables (12/7/26, before the targeted run)
Packet v2 shows each section exactly as the AI sees it (label line with status and effective date); the checkers got only the prompt text of instructions-v4, not its change notes. Meaning search got no table of its own: its misses are what run 2 measures, and the sections it can return are covered by the whole-handbook table.
- v4-keyword-table.csv: miss A9, H5, K03 (search didn't return the section: what the comparison measures, no fix). Unsure: A3, E2, E5, H3, H9, L01, N2, N6, U01, U04, U05.
- v4-whole-table.csv: no misses. Unsure: H3, H5, H9, K06, N4, N6, U01, U02, U04.
- Claude's own read alongside (the personal-records pattern the first checker missed): nothing new. No unsure item is a "we never told the AI" gap; each is covered by an instruction and left for the test to show.
