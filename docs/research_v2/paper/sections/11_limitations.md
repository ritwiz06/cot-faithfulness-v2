# 11. Limitations (stub)

- **Validation is small:** 80 questions, one seed, point estimates for the gate (F §5: the minimum detectable
  difference is about 7 points at r = 0.3). The gate is coarse by design.
- **Two models for the fix study,** both 7-8B: Olmo 3 7B Think and Qwen3 8B. E1 has six settings (Olmo's
  {{PENDING}}).
- **One domain for F:** MMLU-Pro multiple choice, in four categories. F's free-form generalisation (E2 on Sol) was cut
  (E2's amendment 5). E2-lite tests only E1's role contrast on free-form answers, on Voyager's Qwen3 30B, and scores
  no disclosure.
- **Methods not run, for budget and time:**
  - M2 (reliability-randomised RL; F's amendment 2);
  - M3b on Qwen3 8B, and M3c (amendment 7);
  - B4's test on Qwen3 8B, and B6 at three r only (amendment 2).
- **M1's test seeds** retrain on seed 0's data, so they measure training variance, not sampling variance
  (amendment 9).
- **Disclosure** rests on one human annotator plus LLM judges (E5's amendment 1); there is no second human labeller.
- **The exploratory readings** (the frontier, the trained-against-prompted note, the channel split) were made after
  looking at validation data, and are labelled so.
- **EA is a mixture** of right-tool and wrong-tool runs (F §12), not sampled at each r. It is exact for systems whose
  input doesn't depend on r. B6 is run at each r.
- {{TEST: anything the test adds, such as a baseline that doesn't replicate}}.
