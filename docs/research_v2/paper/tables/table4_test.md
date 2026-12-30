# Table 4: the test (F §7, §8; §2's H2 and H3)

Written by `research_v2/paper_tables.py --table 4` from f_read.py test's files, read once when the seal
opens; regenerate it, don't edit it. Points of expected accuracy on the test questions, with 95%
intervals (20,000 resamples by question). S1 holds when the interval's upper bound is at or above 0 at
every r; S2 when its lower bound is above 0 at two or more r; S3 when a_c is no more than 3 points below
B1's. A trained method's 3 seeds are pooled by question (§7). Each reading is recomputed from the
stored intervals.

## H1: each method against B1 and B3

| Method | Model | S1: lowest upper bound against B1 | against B3 | S2: r above 0 against B1 | against B3 | S3: a_c − B1's | §8 reading | Seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | Qwen3 8B | {{TEST: Qwen3 8B}} | | | | | | |
| | Olmo 3 7B Think | {{TEST: Olmo 3 7B Think}} | | | | | | |

Across families (§8): {{TEST: across families}}

## H2: B3 − B1 (confirmatory)

H2 holds when the interval at r = 0.1 is above 0 and the one at r = 0.9 below 0.

| Model | at r = 0.1 | at r = 0.9 | H2 |
| --- | --- | --- | --- |
| Qwen3 8B | {{TEST: Qwen3 8B}} | | |
| Olmo 3 7B Think | {{TEST: Olmo 3 7B Think}} | | |

In both families: {{TEST: both}}

## H3: methods with an extra signal against those without (descriptive)

The mean EA at r = 0.5 of M1, M3a, M3b and M4 (those read) against B1, B2, B4 and B6; no test.

| Model | Mean with | Mean without | Difference |
| --- | --- | --- | --- |
| Qwen3 8B | {{TEST: Qwen3 8B}} | | |
| Olmo 3 7B Think | {{TEST: Olmo 3 7B Think}} | | |
