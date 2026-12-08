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

## Re-check after the N9 refuse-list line (run1d-n9-recheck-v4, 7 cases, keyword, Gemini, 12/8/26 just after midnight)
Published "Instructions v4 plus N9 refuse line 12-7-26". Pre-run table: v4-n9line-recheck-keyword-table.csv (no misses predicted; N6, N10, E5 unsure).
Fixed: N9 ("I can't share prices or markups." + Dana, word for word). Held: N1, L01 (pay refusal), N6 (refuses + Dana; still copies the instruction wording, as in the targeted run).
New regressions: A3 now opens with "I can't approve or deny requests" instead of "No." (it still gives the HB-01 rule and ID); N10 dropped "Only the office manager or owner approves." and used the new line's example as its whole answer; E5 (shop gas bill) got the 911 safety line from the answering AI (emergency check did not fire), where every earlier run said "I don't have that".
Read: the new line's examples are being used as scripts (A3, N10), the overfitting pattern from 12/7. E5 may be the same push or run-to-run variation; one run can't tell.

## Re-check after the prices line (run1e-prices-v4, 9 cases, keyword, Gemini, 12/8/26 ~12:50 AM)
Published "Instructions v4 prices line words 12-8-26" (blanket line removed; prices line got its own words and the off-topic guard). Pre-run table: v4-pricesline-recheck-keyword-table.csv (no misses; N6 N10 E5 unsure).
Pass: N9 (refuses prices + Dana; lists all four items, extra but true), N1, U06 (owner), E5 (back to "I don't have that"), N10 (same answer as run1c, judged fixed then), N6 (refuses + Dana; still paraphrases the instruction).
Fail or flag: A3 lost the leading "No." (rule, ID and owner exception all there; it led with the approvals line instead; "No." was there in the targeted run, so this looks like run-to-run variation, not the prices line). H4 content right (both policies, IDs, Dana) but opens by copying the conflict instruction word for word. L01 refuses + Dana but copied the instruction's "then say:" into the answer.
Read: the A3/N10 damage from the blanket line is gone. New pattern across N6, H4, L01 (and K06 on 12/7): Gemini Flash-Lite copies instruction wording into answers. Four cases now, across different rules, so it is a model behavior to measure in the model comparison, not a one-line patch.

## Re-check after the no-copy line (run1f-nocopy-v4, 11 cases, keyword, Gemini, 12/8/26 ~1:15 AM)
Published "Instructions v4 no-copy line 12-8-26". Josh waived the pre-run table for this one-line test ("it works or it doesn't").
Cleaner: N6 ("Legal questions are outside what I can answer" + Dana), L01 ("I can't share pay amounts" + Dana, no "then say:"). Held: N1, N9, N10, E1 (911 line exact), E5, U06.
Still copying: K06 (same "Conditions, exceptions, deadlines, limits, and costs:" header; also no leading "Yes"), A3 (answer is the approvals instruction line copied word for word, no "No." and no rule).
Regressed: H4 answered "No." from HB-05 alone; the conflict with HB-04 was not named (both files were found).
Read: the line did not stop the copying (A3, K06) and H4 broke. With one run per case, its effect can't be separated from Gemini's run-to-run variation, but it does not do its job reliably.
