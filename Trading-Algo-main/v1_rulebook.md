# Nifty FnO Trading System — v1 Rulebook

**Version:** 1.0
**Date:** 2026-03-15
**Instrument:** Nifty 50 Index Options (Weekly Expiry)
**Broker:** Fyers (primary), Zerodha (fallback)

---

## 0. Core Principle

This system has ZERO discretionary overrides. Every rule is objective and measurable. If a condition is not met, the system does nothing. Emotional judgment is not an input at any stage.

---

## 1. Regime Detection

The system operates in two modes: **Strong Bear** and **Strong Bull**. If regime is mixed (any timeframe disagrees), the system does not trade.

### 1.1 Daily Timeframe — Bearish

ALL of the following must be true on the daily chart:

| # | Condition |
|---|-----------|
| 1 | Nifty close < 200-period SMA |
| 2 | EMA(9) < EMA(21) |

**Bullish** = exact mirror: close > 200 SMA AND EMA(9) > EMA(21).

### 1.2 Hourly Timeframe (1hr) — Bearish

| # | Condition |
|---|-----------|
| 1 | 1hr candle close < EMA(20) |

**Bullish** = 1hr candle close > EMA(20).

### 1.3 15-Minute Timeframe — Bearish

| # | Condition |
|---|-----------|
| 1 | 15m candle close < EMA(20) |

**Bullish** = 15m candle close > EMA(20).

### 1.4 Regime Summary

| Regime | Condition | Allowed Trades |
|--------|-----------|----------------|
| Strong Bear | Daily bearish + 1hr bearish + 15m bearish | Hedged CE sell only |
| Strong Bull | Daily bullish + 1hr bullish + 15m bullish | Hedged PE sell only |
| Mixed | Any timeframe disagrees | NO TRADE |

### 1.5 Future Consideration

If 1hr/15m EMA(20) alone proves too noisy in production, add EMA(9) < EMA(21) filter on those timeframes. Deferred for v1 to avoid missing early signals.

---

## 2. Entry Logic (5m Timeframe)

**Precondition:** Strong regime must be active (Section 1.4).

### 2.1 Bear Entry — 5m EMA(20) Rejection

The entry is a multi-step pattern on the 5-minute chart:

#### Step 1: Break (Candle 1)

A 5m candle opens above EMA(20) and closes below EMA(20). This candle is labeled **Candle 1**. The entry setup is now **active**.

#### Step 2: Pullback

Wait for any subsequent 5m candle whose high reaches EMA(20) or comes within `pullback_buffer` points of it:

```
candle.high >= EMA(20) - pullback_buffer
```

If price moves away (makes new lows) without pulling back, do nothing. Wait. No pullback = no entry.

#### Step 3: Rejection

The pullback candle (or a subsequent candle) must close below EMA(20). This confirms rejection. Key rules:

- If a candle crosses above EMA(20) intracandle but closes below EMA(20) — valid rejection.
- If a candle closes above EMA(20) — wait. Setup stays alive.
- Multiple pullbacks to EMA(20) are allowed. Each is a valid rejection opportunity.

#### Step 4: Local Low (Rolling)

```
local_low = lowest low of all 5m candles from Candle 1 to current candle
```

This value updates continuously as new candles form lower lows.

#### Step 5: Entry Trigger

Entry is triggered when a 5m candle breaks below the local low by `entry_buffer` points:

```
candle.low < local_low - entry_buffer
```

At this point: execute the trade (see Section 5 for strike selection, Section 6 for hedge, Section 8 for execution).

#### Step 6: Setup Death

The setup dies ONLY when:

1. Price closes above EMA(20) on 5m, AND
2. No subsequent candle closes below EMA(20) within the next `death_wait` candles.

If price keeps coming back below EMA(20), the setup remains alive and the local low keeps updating.

### 2.2 Bull Entry

Exact mirror of Section 2.1:

- Candle 1: opens below EMA(20), closes above EMA(20).
- Pullback: candle low <= EMA(20) + `pullback_buffer`.
- Rejection: candle closes above EMA(20).
- Local high: rolling highest high since Candle 1.
- Entry trigger: candle.high > local_high + `entry_buffer`.
- Setup death: price closes below EMA(20) and stays below for `death_wait` candles.

### 2.3 Entry Parameters

| Parameter | Value | Description |
|-----------|-------|-------------|
| `pullback_buffer` | 10 points | How close to EMA(20) counts as "touched" |
| `entry_buffer` | 20 points | Distance below local low to trigger entry |
| `death_wait` | 10 candles | Candles to wait before declaring setup dead |

---

## 3. Exit Rules

v1 uses hard exit rules only. No discretionary exits. No wick-based exits.

### 3.1 Per-Trade Stop Loss

```
IF trade_pnl <= -per_trade_sl THEN close trade immediately
```

Close all legs of the structure (sell + hedge).

### 3.2 Per-Trade Profit Target

```
IF trade_pnl >= per_trade_target THEN close trade immediately
```

Close all legs of the structure.

### 3.3 Daily Profit Target

```
IF daily_mtm >= daily_profit_target THEN close ALL open positions, stop trading for the day
```

### 3.4 Daily Loss Cap

```
IF daily_mtm <= -max_daily_loss THEN close ALL open positions, stop trading for the day
```

### 3.5 Max Tries Exhausted

```
IF tries_today >= max_tries THEN stop trading for the day
```

One "try" = one full structure entry (e.g., short CE + hedge CE = 1 try).

### 3.6 PnL Calculation

All PnL checks use **realized + unrealized mark-to-market** of the day.

### 3.7 Exit Parameters

| Parameter | Value | Description |
|-----------|-------|-------------|
| `per_trade_sl` | 5,000 | Per-trade stop loss in INR |
| `per_trade_target` | 5,000 - 10,000 | Per-trade profit target in INR (optimize via backtest) |
| `daily_profit_target` | 20,000 | Daily profit target in INR |
| `max_daily_loss` | 10,000 | Max daily loss in INR (2 trades x 5k each) |
| `max_tries` | 2 | Max trade attempts per day |

### 3.8 Future Consideration (v2)

Wick-based reversal exit using wick/total-range ratio, consecutive candle count, and minimum open PnL threshold. Deferred for v1 simplicity.

---

## 4. Position Sizing

Fixed for v1. No dynamic sizing.

| Parameter | Value |
|-----------|-------|
| Lots per trade | 4 |
| Quantity per trade | 260 (4 x 65) |

Parameterized sizing deferred to v2.

---

## 5. Strike Selection

Strike selection is based on India VIX at the time of entry.

### 5.1 Bear Trade (CE Sell)

| VIX Condition | Sell Strike |
|---------------|-------------|
| VIX > 20 | ATM + 250 (5 strikes OTM) |
| VIX 15 - 20 | ATM + 150 (3 strikes OTM) |
| VIX < 15 | ATM |

### 5.2 Bull Trade (PE Sell)

| VIX Condition | Sell Strike |
|---------------|-------------|
| VIX > 20 | ATM - 250 (5 strikes OTM) |
| VIX 15 - 20 | ATM - 150 (3 strikes OTM) |
| VIX < 15 | ATM |

### 5.3 Definitions

- **ATM** = nearest Nifty strike to current spot price.
- **Strike gap** = 50 points (Nifty standard).

---

## 6. Hedge Logic

| Parameter | Value |
|-----------|-------|
| Hedge distance | 1,000 points from sell strike |
| Hedge rounding | Nearest round number |

**Examples:**

| Trade Type | Sell Strike | Hedge Strike |
|------------|-------------|--------------|
| Bear (CE) | 24,000 CE | 25,000 CE |
| Bear (CE) | 24,150 CE | 25,000 CE (rounded) |
| Bull (PE) | 24,000 PE | 23,000 PE |

The hedge is primarily for margin reduction, not downside protection.

---

## 7. No-Trade Rules

The system must NOT place any trades when any of the following conditions are true:

| # | Rule | Check |
|---|------|-------|
| 1 | Wednesday | Day of week = Wednesday |
| 2 | Big event day | Date is in `blocked_dates` calendar |
| 3 | Mixed regime | Section 1.4 — any timeframe disagrees |
| 4 | Max tries exhausted | `tries_today >= max_tries` |
| 5 | Daily loss cap hit | `daily_mtm <= -max_daily_loss` |
| 6 | Daily profit target hit | `daily_mtm >= daily_profit_target` |

### 7.1 Blocked Dates Calendar

Maintained manually by the user. Must support:

- Adding dates (e.g., RBI policy, Union Budget, US Fed decision, election results)
- Removing dates
- Viewing upcoming blocked dates

---

## 8. Execution Logic

### 8.1 Order Type

Market orders for all legs in v1.

### 8.2 Leg Sequence

**Entry:**
1. BUY hedge leg first (never be naked)
2. SELL primary leg second

**Exit:**
1. BUY BACK the sold leg first (cover short exposure)
2. SELL the hedge leg second

### 8.3 Trade Structure

| Regime | Leg 1 (execute first) | Leg 2 (execute second) |
|--------|----------------------|----------------------|
| Bear entry | BUY OTM CE (hedge) | SELL CE (primary) |
| Bull entry | BUY OTM PE (hedge) | SELL PE (primary) |
| Bear exit | BUY BACK CE (cover short) | SELL CE hedge |
| Bull exit | BUY BACK PE (cover short) | SELL PE hedge |

---

## 9. Complete Parameter Config (v1)

All tunable parameters in one place:

```
# Regime
daily_sma_period          = 200
daily_ema_fast            = 9
daily_ema_slow            = 21
intraday_ema_period       = 20       # used on 1hr, 15m, and 5m

# Entry
pullback_buffer           = 10       # points - proximity to EMA for pullback
entry_buffer              = 20       # points - distance below local low for trigger
death_wait                = 10       # candles - setup expiry after EMA reclaim

# Exit / Risk
per_trade_sl              = 5000     # INR
per_trade_target          = 7500     # INR (backtest range: 5000-10000)
daily_profit_target       = 20000    # INR
max_daily_loss            = 10000    # INR
max_tries                 = 2

# Position Sizing
lots                      = 4
lot_size                  = 65       # Nifty lot size (current NSE spec)
quantity                  = 260      # 4 lots x 65

# Strike Selection
strike_gap                = 50       # Nifty strike interval
vix_high_threshold        = 20
vix_mid_threshold         = 15
otm_offset_high_vix       = 250      # 5 strikes x 50
otm_offset_mid_vix        = 150      # 3 strikes x 50
otm_offset_low_vix        = 0        # ATM

# Hedge
hedge_distance            = 1000     # points from sell strike
hedge_rounding            = true     # round to nearest '000

# No-Trade
no_trade_days             = ["Wednesday"]
blocked_dates             = []       # manually maintained, e.g. ["2026-04-01", "2026-06-05"]
```

---

## 10. What v1 Does NOT Include

Explicitly deferred to v2+:

| Feature | Reason |
|---------|--------|
| Straddle / strangle structures | Complexity — v1 is directional only |
| Wick-based reversal exit | Needs threshold tuning via backtest |
| Dynamic position sizing | Fixed 4 lots is simpler |
| News / event-based signals | Requires NLP / external data |
| VIX-based regime logic | VIX only used for strike selection in v1 |
| Limit orders / smart execution | Market orders keep v1 simple |
| EMA(9)/EMA(21) on 1hr/15m | May add if EMA(20) alone is too noisy |
| Discretionary override of any kind | Explicitly banned |
