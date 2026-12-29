# Build status

## Verified integration milestone

- Android ARM64 Stockfish APK was built successfully in workflow run `52617413780`.
- The user installed it on a Redmi Pad SE, selected Chess Engine X in Chessis, and played a game.
- The current executable is still unmodified Stockfish; no custom sacrifice analysis is active in Chessis.

## Sacrifice Intelligence progress

- Design and acceptance criteria: `docs/SACRIFICE_INTELLIGENCE.md`.
- A standalone balanced decision policy was added in `app/src/main/cpp/sacrifice_policy.h`.
- Five host-side regression cases were added in `tests/sacrifice_policy_test.cpp`.
- CI now compiles and runs those tests before building the Android APK.
- The policy is not yet connected to Stockfish search and does not affect engine moves.

## Next engineering milestone

Verify the OEX/UCI launch and file-delivery contract, then connect candidate generation and opponent-best-reply search to the policy. Do not advertise sacrifice intelligence as active until that end-to-end path is implemented and tested in Chessis.