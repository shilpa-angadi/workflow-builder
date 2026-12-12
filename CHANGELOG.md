# Changelog

2026-12-12 | initial build | keyless NL->workflow parser: splits "when <trigger> then <action> and <action>" into a trigger + ordered actions over a finite vocabulary (6 triggers, 6 actions), preserving action order and abstaining on out-of-vocabulary pieces. 10 labelled rules: exact-match 0.900 (9/10); 1 documented OOV miss (threshold trigger + SMS). Gate floor 0.80. CI: lint / test (3.12+3.13) / eval / attribution / secrets.
