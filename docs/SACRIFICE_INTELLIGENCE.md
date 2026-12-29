# Sacrifice Intelligence — implementation plan

## Status

Design stage. This document does not claim that sacrifice analysis is already present in the APK. The current APK still contains the unmodified Stockfish engine.

## Integration constraint

Chessis launches an engine through the OEX/UCI integration. A feature that changes engine decisions must therefore sit in the engine process's UCI path or be integrated into the native engine. A separate Android screen or a label in the manifest would not affect the moves played by Chessis.

The first engineering task is to verify the exact OEX executable/provider contract used by Chessis, then introduce a UCI-compatible analysis layer without breaking the existing engine discovery.

## Intended behaviour

1. Obtain a normal baseline search from Stockfish.
2. Identify a bounded set of plausible candidate moves, including material-giving moves and forcing moves.
3. For each candidate, search the resulting position with the opponent to move and use the opponent's strongest reply, not a cooperative line.
4. Compare the candidate against the baseline using the same search budget and score perspective.
5. Estimate compensation from the resulting search score and tactical continuation. Material loss alone must not automatically reject a sacrifice.
6. Reject candidates that allow a clearly winning refutation or have no adequate compensation.
7. Return the best move through standard UCI output. Do not emit custom commentary into the UCI stream.

## Balanced strictness

- Analyse only candidates that pass a plausibility filter; do not spend extra time on every legal move.
- Do not award a sacrifice merely because it creates threats in one attractive principal variation.
- Prefer the opponent's strongest defensive response.
- Use a configurable extra-search budget so normal move selection remains responsive.
- If the extra analysis is inconclusive or times out, fall back to the baseline Stockfish result.

## Safety and correctness requirements

- Preserve standard UCI commands and responses: uci, isready, ucinewgame, position, go, stop, quit, and option handling.
- Preserve legal move generation and all normal Stockfish safeguards by delegating actual chess search to Stockfish.
- Keep stdout strictly UCI-compatible; diagnostics belong on stderr.
- Never claim a candidate is a brilliant move solely from a material sacrifice.
- Add regression tests for normal positions, sound sacrifices, refuted sacrifices, forced mates, and low-time searches.
- Compare strength and latency against unmodified Stockfish before enabling the feature by default.

## Acceptance criteria

The feature is complete only when:
- the analyzer is part of the executable path actually launched by Chessis;
- Chessis still discovers and starts the engine;
- UCI protocol tests pass;
- a sound-sacrifice test position is handled correctly;
- a refuted-sacrifice test position is not incorrectly rewarded;
- the APK is rebuilt and tested on the user's Android device.