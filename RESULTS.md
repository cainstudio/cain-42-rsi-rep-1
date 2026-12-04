# RSI-REP-1 — Representation at matched library size

- **360 arm-cells** (3 capacities × 20 seeds × 6 arms), **8,640 sealed evaluations**, 0 model calls, ~3 s
- Preregistered, salt committed then revealed, sealed bundle, **verifier 31/31**
- Merkle `3d278b1ffd6b2f86f9f2c761445bd80665f1183069e94395f85e12a57f0ad4e7`

Targets: depth-4 compositions. Every library contains the 6 primitives plus macros to
capacity. The solver composes two library items.

## Sealed result (mean of 24)

| cap | PAIR_RANDOM | PAIR_DEV | CHUNK_RANDOM | CHUNK_DEV | MIXED_DEV | ORACLE |
|---|---|---|---|---|---|---|
| 12 | 0.60 | 0.55 | **1.40** | 1.10 | 0.60 | 7.05 |
| 24 | 6.25 | **6.75** | 3.35 | 3.80 | 3.90 | 19.70 |
| 36 | 17.30 | **17.60** | 6.45 | 6.50 | 7.80 | 24.00 |

## Hypotheses

- **H1 CHUNK_DEV > PAIR_DEV: NOT_SUPPORTED** −2.95, 2W/16L.
- **H2 CHUNK_DEV > CHUNK_RANDOM: NOT_SUPPORTED** +0.45, 9W/7L, p 0.402.
- **H3 MIXED_DEV ≥ best single: NOT_SUPPORTED** −2.95.
- **H4 ORACLE bound: SUPPORTED** 19.70 vs 6.75 at cap 24; no violations.
- **H5 representation > selection: NOT_SUPPORTED** −2.95.

## What this means

**Deeper chunks are not the fix.** At matched library size, depth-3 chunks solve
**fewer** depth-4 targets than depth-2 pairs (3.80 vs 6.75), and mixing them is worse
than the best single representation. The oracle still sits at **19.70 vs 6.75**, so a
library of *correct* chunks would help — but dev-based admission cannot find them.
This points back to **selection/content discovery**, not representation depth.

## Limit

Constructed permutation substrate; equal total library size (primitives + macros);
same team wrote the engine and the verifier; **0 external attestations**.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
