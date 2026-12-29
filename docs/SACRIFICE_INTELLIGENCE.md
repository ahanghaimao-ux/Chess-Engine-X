# Sacrifice Intelligence — implementation status

## Current implementation

A first conservative integration is now applied directly to the Stockfish source during the Android build. It is not a separate GUI feature: the code runs in the engine's root-search selection path, which is the process Chessis launches through OEX/UCI.

When the UCI option `Sacrifice Intelligence` is enabled (default: on):

1. Stockfish searches at least four root candidates using MultiPV.
2. The integration considers only candidates with completed, non-inexact root scores.
3. It looks for a principal variation in which the opponent's immediate reply lands on the square the candidate just moved to. This identifies a narrow class of direct piece sacrifices.
4. The opponent reply comes from Stockfish's normal adversarial search, not a cooperative line.
5. The balanced policy accepts the candidate only when the piece value is at least 100 cp and its searched score is no more than 35 cp below the baseline move.
6. If no candidate meets all conditions, the normal Stockfish best move is retained.

The patch is applied by `tools/apply_sacrifice_intelligence.py` during `.github/workflows/android-apk.yml`. The standalone policy and its host-side tests remain in `app/src/main/cpp/sacrifice_policy.h` and `tests/sacrifice_policy_test.cpp`.

## Deliberate limitations

This is a first integration milestone, not a complete sacrifice/brilliant-move detector. It currently recognizes only a direct reply capture onto the moved piece's destination, and only among the small set of root candidates searched by MultiPV. It does not yet recognize delayed sacrifices, exchange sacrifices, positional compensation without a direct capture, or combinations several plies deep. It does not add move annotations to Chessis.

## Verification still required

- The Android CI build must compile the patched upstream Stockfish source.
- UCI startup and option handling must be checked against Chessis.
- Tactical test positions must verify both a sound direct sacrifice and a refuted one.
- Strength and response-time impact must be compared against unmodified Stockfish.
- The rebuilt APK must be installed and tested on the user's Redmi Pad SE.

Do not call the feature fully validated until these checks pass.
