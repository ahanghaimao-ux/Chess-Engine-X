# Chess Engine X

Android OEX package intended for Chessis and other Android chess GUIs that support the Open Exchange engine format.

## Current build target

- Android ARM64 (`arm64-v8a`)
- Stockfish UCI engine built from the official Stockfish source repository during CI
- OEX engine discovery manifest and content provider
- GitHub Actions produces a debug APK artifact; no desktop computer is needed to trigger the build

## Build APK

1. Open the **Actions** tab in this repository.
2. Select **Build Chess Engine X APK**.
3. Press **Run workflow** on branch `main`.
4. When the run succeeds, open it and download the artifact named `Chess-Engine-X-Android-ARM64`.

A push to relevant project files also starts the workflow.

## Install in Chessis

Install the downloaded APK on an ARM64 Android device, then open Chessis and look for **Chess Engine X (Stockfish ARM64)** in its engine selection/settings.

## Important development status

This is the first integration milestone: a Stockfish-based OEX engine package. The custom sacrifice-analysis and brilliant-move detection layer requested for Chess Engine X is **not implemented yet**. A successful CI build and a real Chessis device test are required before calling the APK verified.

## Sacrifice Intelligence

The initial design and acceptance criteria are documented in [docs/SACRIFICE_INTELLIGENCE.md](docs/SACRIFICE_INTELLIGENCE.md). This is a design milestone only; the analyzer is not yet wired into the UCI engine and does not change playing strength in the current APK.

## Licensing

Stockfish is distributed under GPLv3. The APK build downloads the official Stockfish source at build time. Keep the corresponding source and license notices with redistributed builds.
