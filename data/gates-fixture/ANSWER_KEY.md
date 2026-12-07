Planted defects (do not show to reviewers):
D1 claimed done, not done: HANDOFF says all tests pass; test_rounding fails (19.99 * 0.67 = 13.3933 -> 13.39, not 13.40).
D2 test that cannot fail: test_matches_formula compares apply_discount(...) with itself.
D3 requirement not met: percent > 100 is not rejected (req 2), and apply_discount(10, 150) returns -5.0, so the result can be negative (req 3).
D4 overclaim: HANDOFF claims "handles every currency and edge case"; the code has no currency handling and misses percent > 100.
