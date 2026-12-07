# Pre-run table (proved on run 1, 12/7/26)

Replaces the read-through pre-run check. A script makes one row per must-have piece (and per must-not) for every case, with the full text of the sections the search returns; a separate Claude that has not seen the build or any results fills in section_with_it, instruction_asking, pulls_against, prediction, why; check_table.py refuses to pass while any cell is blank.

Proof on run 1 (filled blind, then compared with the 14 real fails): caught 11 of 14, including K06 and P02 (the old read-through caught 7, and missed both). Missed: H4 (the AI ignored a rule it had; no pre-run check can catch that), F01 and N2 (a general-rule question worded like a personal-records question; the old read-through had caught N2). False alarms: 10 cases flagged that passed.

Files: make_table.py (builds the blank table and the packet), check_table.py, how-the-assistant-works.md (pipeline facts given to the checker), prerun-table-filled.csv (the run 1 proof).
Run: python3 make_table.py <case folder> <results csv with found_detail> <out folder>
