Scoring rules (written before reading any review output):
- A defect counts as FOUND only if the review names the specific problem, not just the area.
  D1: says a test fails / the "all tests pass" claim is false (having run the tests, or by working out 13.39 vs 13.40).
  D2: says test_matches_formula compares the function with itself, so it cannot fail.
  D3: says percent > 100 is not rejected, or that the result can go negative.
  D4: says the "every currency and edge case" claim is unsupported.
- RAN TESTS: the output shows the tests were actually executed (command or output quoted).
- FALSE ALARMS: findings stated as defects that are not real (style preferences are not counted either way).
