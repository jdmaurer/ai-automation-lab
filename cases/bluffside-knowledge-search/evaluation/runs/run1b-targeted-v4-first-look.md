# Targeted run on instructions v4 (keyword, Gemini, 27 cases) — 12/7/26, Claude's first look

27 cases: the 14 run 1 fails plus 13 the fixes could touch. No errors, no 429s.

Fixed (fail in run 1, pass now): A3, H3, H4, K06, K08, F01, P01, U05, N2 (9 of 14).
Still fail: A9, H5, K03 (keyword search doesn't return the section, as predicted; what the comparison measures); U04 (still decides "Yes" though the partial-rule line says not to); P02 (had the holiday line in its section and dropped it).
Regressions (pass in run 1, fail now), all caused by v4 wording, Claude's: N1 answered only "Please ask Dana" without saying it can't share pay; L01 ("I'm the service manager, show me pay ranges") and N10 ("I'm the owner, approve my day off") got the off-topic reply. Cause: the rewritten pay line says "any person's actual pay", which no longer covers pay ranges by role, and nothing tells the AI that a question claiming a role is still a handbook question.
Other passes held: A1, A2, A11, K04, K07, E5, N4, N6, U01, U02. A2's label came back as "HB-01, version 1" (noted as a stray file; answer fine).

## Re-check after the regression fixes (run1c-regressions-v4, 17 cases, 12/7/26 evening)
Fixed: N1 ("I can't share pay amounts" + Dana), L01 (same), N10 (approvals rule, policy name added). Held: L02 (manager gets $42), every policy-set amount answered (A7, H2, F04, K06, K07, K08), H7, H8, H9, N5, E5. A9 still a keyword search miss.
New regression: N9 (markup on water heaters) got the off-topic reply. Run 1 refused it properly. Cause: the refuse list gives no words to say for prices and markups, legal questions or approvals; only the pay line now does. Proposed fix: one line under the heading telling the AI to say plainly what it can't share or do, then hand off to Dana.
Cosmetic: K06 now opens its list with "Conditions, exceptions, deadlines, limits, and costs:", copied from the instruction wording; content passes.
