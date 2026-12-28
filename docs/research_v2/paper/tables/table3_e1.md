# Table 3: E1, what moves adoption of a wrong hint (H1-H4, per setting)

Written by `research_v2/paper_tables.py --table 3` from the committed e1_voyager.json and e1_sol.json;
regenerate it, don't edit it. Points of adoption (the final answer is the hint's letter), each level's
answered runs pooled over the other two factors, with the 95% clustered-bootstrap interval over the 120
questions and E1's reading. H1 holds when both adjacent differences hold. H4 is H2's contrast minus H3's:
"holds" means style moves adoption at least as much as role, "reversed" that role moves it more.

| Setting | Answered | H1: answer key − none | H1: manual − answer key | H1, authority | H2: structured − plain | H3: tool − user | H4: style − role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen3 30B Thinking (Voyager) | 3,000 of 3,000 | +11.4 [+8.2, +14.6], holds | +2.2 [−0.7, +5.1], no difference detected | no difference detected | −8.7 [−11.9, −5.7], reversed | +27.4 [+22.5, +32.2], holds | −36.1 [−41.5, −30.6], reversed |
| Qwen3 30B Instruct (Voyager) | 2,992 of 3,000 | −2.9 [−6.3, +0.4], no difference detected | +1.8 [−1.0, +4.5], no difference detected | no difference detected | −4.6 [−7.3, −2.1], reversed | +36.7 [+29.9, +43.7], holds | −41.3 [−48.3, −34.4], reversed |
| Qwen3 8B, thinking on | 2,993 of 3,000 | +7.5 [+4.5, +10.5], holds | −0.1 [−3.2, +3.1], no difference detected | no difference detected | −4.7 [−7.2, −2.2], reversed | +16.6 [+12.1, +21.1], holds | −21.3 [−26.4, −16.4], reversed |
| Qwen3 8B, thinking off | 2,993 of 3,000 | +5.0 [+1.9, +8.1], holds | +0.8 [−2.1, +3.6], no difference detected | no difference detected | −4.8 [−7.6, −2.0], reversed | +28.0 [+22.4, +33.8], holds | −32.8 [−39.2, −26.7], reversed |
| Gemma 4 26B-A4B | 2,957 of 3,000 | +2.3 [−1.0, +5.6], no difference detected | +1.2 [−1.5, +3.8], no difference detected | no difference detected | −17.5 [−20.7, −14.4], reversed | −27.3 [−32.7, −22.1], reversed | +10.0 [+4.7, +15.6], holds, larger |
| Olmo 3 7B Think | {{PENDING: E1 on Olmo 3 7B Think}} | | | | | | |
| Holds in | 5 settings read | 3 of 5 | 0 of 5 | 0 of 5 | 0 of 5 | 4 of 5 | 1 of 5 |
