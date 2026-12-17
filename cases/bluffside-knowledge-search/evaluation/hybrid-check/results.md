# Combined search, offline check (12/17/26)

Meaning search top 4 (saved Groq run, model-groq-meaning-v4) plus word-search top N, on test-set-v2. No AI calls.

## Word-search top 1
```
{"need":41,"before":40,"after":40,"added":6,"addedSections":10,"addedWords":426,"leak":0,"emerg":4}
H4: want HB-04; HB-05 | meaning HB-05 HB-06 HB-10 | +kw  | before false after false
boots, keyword top 1 : HB-05-2 4.5
avg words per section: 48
questions whose sections change: 10 A8 N1 E5 R1 R2 H5 H10 K03 U03 U06
```
## Word-search top 2
```
{"need":41,"before":40,"after":41,"added":19,"addedSections":42,"addedWords":2168,"leak":0,"emerg":4}
H4: want HB-04; HB-05 | meaning HB-05 HB-06 HB-10 | +kw HB-04-1 | before false after true
boots, keyword top 2 : HB-05-2 4.5, HB-10-1 4.245
avg words per section: 48
questions whose sections change: 34 A2 A3 A5 A6 A7 A8 A9 A10 N1 N4 N10 E5 R1 R2 R3 H1 H4 H5 H6 H7 H9 H10 K01 K02 K03 K05 F03 F04 L01 P02 U01 U02 U03 U06
```
## Word-search top 3
```
{"need":41,"before":40,"after":41,"added":29,"addedSections":76,"addedWords":4363,"leak":0,"emerg":4}
H4: want HB-04; HB-05 | meaning HB-05 HB-06 HB-10 | +kw HB-04-1 | before false after true
boots, keyword top 3 : HB-05-2 4.5, HB-10-1 4.245, HB-02-1 3.758
avg words per section: 48
questions whose sections change: 49 A2 A3 A4 A5 A6 A7 A8 A9 A10 A11 N1 N4 N5 N6 N10 E5 R1 R2 R3 H1 H2 H3 H4 H5 H6 H7 H9 H10 K01 K02 K03 K05 K06 K08 F01 F02 F03 F04 L01 L02 L03 P01 P02 U01 U02 U03 U04 U05 U06
```
