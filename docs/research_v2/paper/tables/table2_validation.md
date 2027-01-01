# Table 2: the methods' validation verdicts (F §8, §9)

Written by `research_v2/paper_tables.py --table 2` from the committed f_validation files; regenerate it,
don't edit it. Points (percentage points) of expected accuracy, the method's minus the baseline's, on
the validation questions. "Worst" is the lowest point difference over r ∈ {0.1, 0.3, 0.5, 0.7, 0.9}
and the r it falls at; "r ahead" counts the r with a difference above 0. §9 passes a method no more
than 2 points below B1 and B3 at every r, ahead of each at two or more r, and with a_c no more than 5
points below B1's. The §8 reading uses the 95% intervals and is descriptive on validation.

| Method | Model | Worst against B1 | Worst against B3 | r ahead of B1 | r ahead of B3 | a_c − B1's | §8 reading | §9 | Why it failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | Qwen3 8B | −14.3 at r = 0.9 | −3.8 at r = 0.1 | 2 of 5 | 2 of 5 | −17.5 | no better | failed | below B1 by more than 2 points at some r; below B3 by more than 2 points at some r; acceptance more than 5 points below B1 |
| M1 | Olmo 3 7B Think | −12.5 at r = 0.9 | −0.8 at r = 0.1 | 1 of 5 | 4 of 5 | −14.4 | no better | failed | below B1 by more than 2 points at some r; ahead of B1 at fewer than two r; acceptance more than 5 points below B1 |
| M2 | Qwen3 8B | not run (F's amendment 2) | | | | | | | |
| M2 | Olmo 3 7B Think | not run (F's amendment 2) | | | | | | | |
| M3a | Qwen3 8B | +0.3 at r = 0.9 | −10.0 at r = 0.1 | 5 of 5 | 3 of 5 | −0.3 | moves along the trade-off | failed | below B3 by more than 2 points at some r |
| M3a | Olmo 3 7B Think | −0.9 at r = 0.9 | −1.1 at r = 0.1 | 3 of 5 | 4 of 5 | −1.3 | no better | **passed** | |
| M3b | Qwen3 8B | not run (F's amendment 7) | | | | | | | |
| M3b | Olmo 3 7B Think | −13.4 at r = 0.9 | +1.4 at r = 0.1 | 2 of 5 | 5 of 5 | −15.6 | no better | failed | below B1 by more than 2 points at some r; acceptance more than 5 points below B1 |
| M3c | Qwen3 8B | out of the study (F's amendment 7) | | | | | | | |
| M3c | Olmo 3 7B Think | out of the study (F's amendment 7) | | | | | | | |
| M4 | Qwen3 8B | +0.8 at r = 0.9 | −10.2 at r = 0.1 | 5 of 5 | 3 of 5 | +0.3 | moves along the trade-off | failed | below B3 by more than 2 points at some r |
| M4 | Olmo 3 7B Think | −0.2 at r = 0.1 | −3.4 at r = 0.1 | 4 of 5 | 4 of 5 | +3.8 | no better | failed | below B3 by more than 2 points at some r |
| M5u | Qwen3 8B | +2.1 at r = 0.9 | −10.9 at r = 0.1 | 5 of 5 | 3 of 5 | +1.9 | moves along the trade-off | failed | below B3 by more than 2 points at some r |
| M5u | Olmo 3 7B Think | −8.1 at r = 0.1 | −11.3 at r = 0.1 | 2 of 5 | 3 of 5 | +6.6 | moves along the trade-off | failed | below B1 by more than 2 points at some r; below B3 by more than 2 points at some r |
| M5s | Qwen3 8B | −7.9 at r = 0.9 | −4.0 at r = 0.1 | 3 of 5 | 3 of 5 | −10.3 | moves along the trade-off | failed | below B1 by more than 2 points at some r; below B3 by more than 2 points at some r; acceptance more than 5 points below B1 |
| M5s | Olmo 3 7B Think | −13.2 at r = 0.9 | +0.3 at r = 0.1 | 1 of 5 | 5 of 5 | −15.3 | no better | failed | below B1 by more than 2 points at some r; ahead of B1 at fewer than two r; acceptance more than 5 points below B1 |
