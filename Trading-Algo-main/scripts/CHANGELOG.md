# Pine Script Strategy — Changelog

## v3.1 — "Fresh Candle 1" (2026-03-20)
**File:** `v3.1_short_noregime.pine`
- New Candle 1 restarts setup even if one is already active (prevents stale local lows)
- Fixes missed entries when price chops around EMA and re-crosses

## v3.0 — "Short No Regime" (2026-03-20)
**File:** `v3_short_noregime.pine`
- Removed all multi-timeframe regime detection
- Pure 5m EMA(20) crossover + continuation entries
- For A/B comparison against v2 to measure regime filter impact
- Continuation entry no longer requires EMA touch — enters on local low break after 10+ bars below EMA
- Added 3:15 PM EOD close + no new entries after 3:15
- Wednesday no-trade default changed to false

## v2.0 — "Short Only" (2026-03-20)
**File:** `v2_short.pine`
- Short-only strategy (no bull/long trades)
- Crossover + continuation entry (bear side only)
- Candle 1 detection independent of regime (regime checked at entry trigger only)
- Setup dies when regime turns off (prevents stale local lows across regime gaps)
- Explicit stop/limit exit prices (fixed tick interpretation bug from v1.1)
- Per-trade TP changed to 20,000 INR
- Added 3:15 PM EOD close + no new entries after 3:15
- Added debug markers: regime ON/OFF (red/gray dots), pullback flagged (yellow diamond), setup died (blue X)

## v1.1 — "Continuation Entry" (2026-03-20)
**File:** `v1.1_strategy.pine`
- Added continuation entry for strong trend days (price stays below EMA without crossing)
- Activates after N consecutive candles below EMA + touch-and-reject from EMA
- Fixed qty from 195 to 260 (4 lots x 65)
- Fixed pullback flag (sticky) and local low ordering bugs from v1

## v1.0 — "Original" (2026-03-20)
**File:** `v1_strategy.pine`
- Candle 1 crossover + pullback + rejection + local low break
- Multi-timeframe regime: Daily (200SMA + EMA9/21), 1hr (EMA20), 15m (EMA20)
- Strong bear/bull = all 3 TFs aligned
- Per-trade SL/TP, daily limits, max tries
- Info table with regime status, setup state, local level, daily stats

---

## Bug Fixes Log

| Version | Bug | Fix |
|---------|-----|-----|
| v1→v1.1 | `pulled_back` checked on entry candle, not prior candle | Made `bear_had_pullback` a sticky flag |
| v1→v1.1 | `local_low` updated before entry check (self-chasing) | Moved local_low update after entry check |
| v1.1→v2 | `loss`/`profit` params in strategy.exit interpreted as ticks | Switched to explicit `stop`/`limit` price levels |
| v2 | Setup stays alive through regime-off periods with stale local low | Kill setup when `strong_bear` turns false |
| v3→v3.1 | New Candle 1 ignored when setup already active | Allow Candle 1 to restart setup in any state |
