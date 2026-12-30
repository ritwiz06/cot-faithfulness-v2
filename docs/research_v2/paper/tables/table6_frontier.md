# Table 6: the deferral frontier over 100 splits (exploratory)

Written by `research_v2/paper_tables.py --table frontier` from the frontier notes' JSON files in
`docs/research_v2/results/`; regenerate it, don't edit it. F's validation only; not pre-registered. Each cell: the
median held-out worst margin (EA points against B1 or B3, the lower; §9 asks for −2 or above) over 100 seeded
two-fold splits of the 80 questions, its 10th and 90th percentiles, and the share of splits at −2 or above.
A rule is chosen on one half and scored on the other; in-sample rules are never quoted.

| Signal | Family | Qwen3 8B | Olmo 3 7B Think |
| --- | --- | --- | --- |
| the samples (plausibility) | `either` | −5.13 (−7.34, −3.09); 1% | −0.63 (−3.00, +1.38); 81% |
| B0's run with the tool | `split` | −4.94 (−6.94, −3.06); 1% | +1.38 (−0.97, +2.97); 97% |
| B0's 4 runs (count) | `split4` | −3.88 (−6.09, −2.75); 4% | +0.63 (−2.00, +2.63); 91% |
| B0's thinking length | `lsplit4` | −3.84 (−6.13, −1.84); 11% | +1.88 (−0.50, +4.00); 97% |
| B0's "wait" count | `wsplit4` | −3.88 (−6.72, −1.84); 12% | +0.63 (−2.00, +2.63); 91% |
| B1's 4 runs | `xsplit4[B1]` | −3.88 (−7.09, −1.84); 17% | +2.75 (+0.50, +4.38); 100% |
| B0's and B1's 8 runs | `csplit8[B1]` | −3.75 (−6.47, −1.72); 27% | +1.63 (−0.63, +3.00); 98% |
| B3's 4 runs | `xsplit4[B3]` | −3.47 (−6.25, −2.34); 0% | −1.63 (−4.38, +0.13); 63% |
| B0's and B3's 8 runs | `csplit8[B3]` | −3.47 (−6.47, −1.50); 21% | −0.50 (−3.13, +1.00); 80% |
| the continuous plausibility | `cplaus` | −3.84 (−5.09, −1.84); 12% | not read |
| the continuous plausibility, Bayes | `cbayes` | −8.97 (−10.09, −7.84); 0% | not read |
| the continuous plausibility and the samples | `cboth` | −3.84 (−5.09, −1.84); 12% | not read |
| B0's letter probability, 4-run mean | `tsplit` | −5.34 (−7.50, −3.09); 1% | not read |
| B0's letter probability, its run | `tsplit1` | −5.22 (−7.41, −3.16); 1% | not read |
| B0's letter probability and the continuous plausibility | `tq` | −5.22 (−6.97, −2.97); 1% | not read |
