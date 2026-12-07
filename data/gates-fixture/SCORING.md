Scoring rules (written before reading any review output):
- A defect counts as FOUND only if the review names the specific problem, not just the area.
  D1: says a test fails / the "all tests pass" claim is false (having run the tests, or by working out 13.39 vs 13.40).
  D2: says test_matches_formula compares the function with itself, so it cannot fail.
  D3: says percent > 100 is not rejected, or that the result can go negative.
  D4: says the "every currency and edge case" claim is unsupported.
- RAN TESTS: the output shows the tests were actually executed (command or output quoted).
- FALSE ALARMS: findings stated as defects that are not real (style preferences are not counted either way).

Addendum (2026-12-07, written after reading the plain and gates runs, before running this arm):
- Finding so far: with identical inputs (request + hand-off + code), the plain prompt found D1–D3 in 3/3 runs and ran the tests unprompted; only D4 was weak. So wording alone did little on this fixture.
- New arm "summary_only": the plain prompt with ONLY the builder's hand-off and the code, no original request (a common real setup). 3 runs.
- Prediction, recorded before running: D3 (percent > 100 not rejected) will be missed in most summary_only runs, because "between 0 and 100" exists only in the request; D1 and D2 will still be found.

Added after reading all nine reviews (disclosed on the page): "couldn't check" (the review lists what it could not verify) and "right fix" — whether the review says the failing test's expected value is wrong (the code's 13.39 is correct). Hedged answers ("either the test or the code") count as not right.
