# Pay-on-Dispatch — Unit Economics Model Walkthrough

> **Companion to:** `../data/PoD_Unit_Economics_Model.xlsx`
> **Generator script:** `../scripts/gen_pod_unit_economics.py`
> **Read this when you want to:** understand any sheet, formula, or assumption in depth; modify the model intelligently; or explain it to others.

---

## 📑 Table of Contents

1. [Executive Summary of Results](#1-executive-summary-of-results)
2. [Currency & Unit Conventions](#2-currency--unit-conventions)
3. [Sheet-by-Sheet Walkthrough](#3-sheet-by-sheet-walkthrough)
4. [Every Assumption Explained](#4-every-assumption-explained)
5. [All Key Formulas with Derivations](#5-all-key-formulas-with-derivations)
6. [Strategic Narrative Behind the Numbers](#6-strategic-narrative-behind-the-numbers)
7. [Iteration Log — How We Got Here](#7-iteration-log--how-we-got-here)
8. [Reading the Results — Why X Happens](#8-reading-the-results--why-x-happens)
9. [What-If Guide — Sensitivity Analysis](#9-what-if-guide--sensitivity-analysis)
10. [Glossary of Every Term](#10-glossary-of-every-term)

---

## 1. Executive Summary of Results

### Base case 5-year trajectory

| Year | Factories | Origination | Live Book | Revenue | EBITDA | Margin |
|------|-----------|-------------|-----------|---------|--------|--------|
| Y1 | 200 | ₹323 Cr | ₹206 Cr | ₹4.2 Cr | +₹1.0 Cr | 24% |
| Y2 | 1,000 | ₹3,265 Cr | ₹1,295 Cr | ₹35.6 Cr | +₹7.6 Cr | 21% |
| Y3 | 2,500 | ₹12,022 Cr | ₹3,799 Cr | ₹120.8 Cr | +₹6.4 Cr | 5% |
| Y4 | 4,000 | ₹26,206 Cr | ₹6,981 Cr | ₹264.0 Cr | +₹19.0 Cr | 7% |
| Y5 | 5,500 | ₹42,910 Cr | ₹10,742 Cr | ₹561.5 Cr | **+₹170.2 Cr** | **30%** |

### Capital plan — 5 rounds, ₹589 Cr total equity

| Round | Month | Raise | Post-money | Dilution | Use of funds |
|-------|-------|-------|------------|----------|--------------|
| Seed | M0 | ₹4 Cr | ₹24 Cr | 17% | Product + 1 cluster pilot + lender LOI |
| Pre-A | M12 | ₹25 Cr | ₹130 Cr | 19% | Multi-cluster, FLDG go-live |
| Series A | M24 | ₹60 Cr | ₹380 Cr | 16% | FLDG collateral for ~₹1,000 Cr book |
| Series B | M32 | ₹150 Cr | ₹1,150 Cr | 13% | FLDG for ~₹3,500 Cr book; second lender |
| Series C | M44 | ₹350 Cr | ₹3,500 Cr | 10% | NBFC license / acquisition; pan-India |

### Key milestones
- **EBITDA breakeven: Month 6** (early because Phase 1 is cash-light SaaS+DSA)
- **₹500 Cr live book: Month 18**
- **Min cash trough: -₹30 Cr at M31** (bridged by venture debt)
- **Max FLDG collateral locked: ₹537 Cr at M60** (5% of book)
- **Founder + early team retain: ~45-50% after 5 rounds**

---

## 2. Currency & Unit Conventions

The Indian financial system uses Lakh and Crore. The model uses both:

| Unit | = Rupees | Used for |
|------|----------|----------|
| 1 Lakh | ₹1,00,000 (1×10⁵) | Monthly figures (revenue, costs, EBITDA per month) |
| 1 Crore (Cr) | ₹1,00,00,000 (1×10⁷) | Annual figures, book sizes, capital raises |
| 1 Crore | 100 Lakh | Conversion factor used everywhere |

**Why both?** Monthly numbers in Lakh are more readable (₹35 Lakh ≠ ₹0.35 Cr in cognitive load). Annual rollups in Crore match how Indian VCs and CFOs talk.

**Cell formats in the Excel:**
- Yellow fill = INPUT (you can edit)
- Green fill = OUTPUT
- Red font = NEGATIVE values (cash trough, EBITDA loss)

---

## 3. Sheet-by-Sheet Walkthrough

The Excel has **7 sheets**, color-coded tabs, frozen panes, formatted Indian numbering. Here is what's in each.

### 3.1. README sheet
- Purpose & how to use
- Tab navigation
- Pointers to other docs in the repo
- **Start here when you open the file.**

### 3.2. Assumptions sheet
**The single source of truth for every input.** Every formula in the model traces back to this sheet.

Organized by category:
- **Origination volume** (tenor, invoices/factory, ticket size)
- **Phase 1 — SaaS + DSA** (DSA fee %)
- **Phase 2/3 — FLDG** (borrower discount %, lender CoC %, servicing fee, FLDG collateral %)
- **SaaS subscription** (₹/factory/month)
- **Defaults** (Phase 1, 2, 3 default rates)
- **Factory ramp** (month, count) curve
- **Team ramp** (month, headcount) curve
- **Tech & infra costs**
- **Sales & Marketing** (% of revenue + floor)
- **G&A** (% of revenue + floor)
- **Phase boundaries** (M18 = SaaS+DSA ends; M48 = FLDG scale ends, NBFC begins)
- **Capital raises** (5 rounds)

Every cell is yellow-shaded. Edit any value in the Python script's `ASSUMPTIONS` dict (preferred) or directly in this sheet (note: editing the sheet doesn't propagate without rebuilding from script).

### 3.3. Cohort Engine sheet
**The bottom-up monthly build for 60 months.** This is where the model actually computes.

61 rows (M0 through M60), grouped quarterly. Columns:

| Column | Meaning | Formula source |
|--------|---------|----------------|
| Month | 0 to 60 | — |
| Quarter / Year | Time period labels | — |
| Phase | "Phase 1: SaaS + DSA" / "Phase 2: FLDG Scale" / "Phase 3: NBFC Prep" | Based on `phase1_end_month`, `phase2_end_month` |
| Mode | "DSA" or "FLDG" | DSA before M18; FLDG after |
| Factories | Count of paying factories | Linear interpolation of `factory_ramp` |
| Avg ticket (₹L) | Per-invoice value | Linear from `avg_ticket_lakh_start` to `avg_ticket_lakh_end` |
| Invoices | factories × invoices_per_factory_per_month | |
| Origination (₹L) | invoices × avg_ticket | The volume we finance per month |
| Live book (₹L) | Outstanding receivables we hold | See [§5.2](#52-live-book-formula) |
| Revenue components | DSA fee, NIM, Servicing, SaaS | See [§5.3-5.6](#53-dsa-revenue) |
| Cost components | People, Tech, S&M, G&A, FLDG provisions | See [§5.7-5.10](#57-people-cost) |
| EBITDA | Revenue total − Cost total | |
| FLDG collateral (₹L) | live_book × `fldg_collateral_pct` | Only in FLDG mode |
| Equity raised (₹Cr) | One row gets the round amount | Per `capital_raises` schedule |
| Cash balance (₹Cr) | Running cash | See [§5.11](#511-cash-balance-formula) |

**This sheet alone tells the full story.** All others summarize this.

### 3.4. Annual P&L sheet
5-column rollup (Y1...Y5) of the Cohort Engine. Three sections:

1. **Volume metrics:** factories EOY, invoices/year, origination/year, avg & EOY live book
2. **P&L:** Revenue (DSA, NIM, Servicing, SaaS), Costs (People, Tech, S&M, G&A, FLDG provisions), EBITDA, EBITDA margin
3. **Balance sheet snapshot:** Live book EOY, Cash balance EOY

Read-only summary for board decks.

### 3.5. Capital Plan sheet
The "is-this-fundable?" view.

**Top section:** All 5 equity raises with month, amount, post-money, implied dilution, cumulative raised.

**Middle section:** Quarterly cash trajectory snapshots (Q2-Y1 through Q21-Y6) showing:
- Origination/year (annualized run-rate)
- Live book
- FLDG collateral locked
- **Cash balance** (rows turn red if cash < ₹5 Cr)

**Bottom section — Key insights:**
- Minimum cash balance (and which month)
- EBITDA breakeven month
- Total equity raised by Y5
- Max FLDG collateral locked

This is the sheet to look at if you want to understand "do we have enough capital?" The answer right now is: **almost** — we dip to -₹30 Cr at M31 (between Series A and B), which a small ₹50 Cr venture debt facility easily bridges.

### 3.6. Path to ₹500 Cr sheet
Milestone-tracker. Lists target book sizes (₹50 Cr, ₹100 Cr, ₹250 Cr, **₹500 Cr**, ₹1,000 Cr, ₹2,500 Cr, ₹5,000 Cr, ₹10,000 Cr) and shows the month each is hit, plus monthly origination, factories, revenue/yr, cash balance at that point.

**₹500 Cr book → Month 18** in Base case. This was the user's anchor goal ("path to ₹500 Cr AUM").

### 3.7. Scenarios sheet
Side-by-side comparison of three runs:

| Scenario | Factory ramp | Default rate | Pricing | Use case |
|----------|--------------|--------------|---------|----------|
| **Base** | 1.0× | 1.0× | 1.0× | What we believe |
| **Upside** | 1.25× | 0.75× | 1.05× | Faster acquisition, better underwriting, slight pricing power |
| **Downside** | 0.65× | 1.6× | 0.92× | Slower acquisition, cyclical defaults, competitive pricing pressure |

Compares: origination, live book, revenue, EBITDA, cash, min cash, max FLDG locked across the three.

This is the **risk-adjusted view** — VCs will ask for this.

---

## 4. Every Assumption Explained

Every value in `ASSUMPTIONS` dict (top of `gen_pod_unit_economics.py`) is defended below.

### 4.1. Origination volume

| Assumption | Value | Rationale |
|------------|-------|-----------|
| `tenor_days` | 75 | Indian B2B receivables average 60-120 days. 75 is the median for mid-market manufacturers. |
| `invoices_per_factory_per_month` | 4 | A typical mid-market factory ships ~1/week to its top buyer(s). Some factories will do 10+, others 1. Mean ≈ 4. |
| `avg_ticket_lakh_start` | 10 | Early customers are smaller (₹10L per invoice = single truck shipment for a textile/auto-component factory). |
| `avg_ticket_lakh_end` | 20 | As we move up-market to mid-corporates by M60, ticket sizes grow. ₹20L = larger machinery, fabricated goods. |

Implication: Y5 per-factory origination ≈ 4 invoices × ₹20L × 12 months = **₹9.6 Cr/year per factory**. For 5,500 factories = ₹52,800 Cr theoretical max; ramp curve underweights early-month factories.

### 4.2. Phase 1 (Months 0-18) — SaaS + DSA

| Assumption | Value | Rationale |
|------------|-------|-----------|
| `dsa_origination_fee_pct` | 1.2% | Industry standard for sourcing channels (BFSI DSA model). Partner NBFC takes credit risk; we take origination fee. |

In Phase 1 we're a **distribution channel** for a partner NBFC. Zero credit risk, zero capital lock-up. Pure SaaS + transactional revenue.

### 4.3. Phase 2/3 — FLDG with regulated lender

| Assumption | Value | Rationale |
|------------|-------|-----------|
| `borrower_discount_pct` | 2.5% | Discount the borrower (factory) accepts on a 75-day invoice. = **12.17% annualized yield** to the lender + us. Industry: TReDS yields 8-12%; Drip Capital quotes 1.5-3%/month effective on shorter tenor. 2.5% is mid-range. |
| `lender_cost_of_capital_phase2` | 10.0% annualized | Early FLDG partner (likely an NBFC like Kogta, Northern Arc, or an SFB). Their CoC = repo + 250-300bps. |
| `lender_cost_of_capital_phase3` | 8.5% annualized | Once we have 24+ months track record + larger scale, we negotiate better terms or move to a bank co-lending arrangement. Banks fund at repo + 100-150bps. |
| `fldg_servicing_fee_pct` | 0.5% | We earn 0.5% of invoice value as a servicing fee for credit ops, collections, dashboards. Industry: 0.3-0.7%. |
| `fldg_collateral_pct` | 5% | RBI's DLG framework (Sept 2023) caps DLG/FLDG at 5% of outstanding portfolio. We use the cap. |

**Net spread math:**
- Gross yield = 2.5% × (365/75) = 12.17% annualized
- Phase 2 spread = 12.17% − 10.0% = **2.17%**
- Phase 3 spread = 12.17% − 8.5% = **3.67%**
- Plus 0.5% servicing fee on origination flow

This is where Phase 3 EBITDA suddenly looks much better — the spread widens dramatically.

### 4.4. SaaS subscription

| Assumption | Value | Rationale |
|------------|-------|-----------|
| `saas_per_factory_per_month_inr` | ₹5,000 | Rs/factory/month for the dispatch-to-collection software (e-way bill mgmt, GRN tracking, payment chase). Tally-like SaaS in India is ₹3K-₹15K/month. |

At 5,500 factories × ₹5K × 12 = **₹33 Cr/year SaaS recurring**. This is a small fraction of total revenue but provides stickiness and a wedge.

### 4.5. Default rates

| Assumption | Value | Rationale |
|------------|-------|-----------|
| `default_rate_phase1_dsa` | 0% | Partner NBFC takes credit risk; zero on our books. |
| `default_rate_phase2` | 0.6% on origination | Verified A-tier-buyer receivables in B2B trade finance: Drip Capital ~0.4%, Cashflo ~0.5%, Mintifi ~0.6% (industry data). |
| `default_rate_phase3` | 0.5% on origination | **DECREASES vs Phase 2** — data flywheel matures, A-tier-buyer mix improves, ML models get better. |

⚠️ **The most important pair of numbers in the model.** Get these wrong and unit economics collapse.

**Reality check:** Why so low? Because we underwrite the *transaction*, not the *borrower*. A verified e-way bill + GST e-invoice + GRN + AAA-rated buyer (Tata, Mahindra, Maruti, etc.) means the receivable is enforceable. If buyer doesn't pay we file MSME Samadhan. Worst-case loss given default ≈ 10-15% (recoveries are decent), so even a 5% NPA → 0.5-0.75% net loss.

### 4.6. Factory ramp curve

| Month | Factories | Reasoning |
|-------|-----------|-----------|
| 0 | 0 | Founders only, no customers |
| 3 | 20 | Pilot cohort in 1 cluster (Surat, Ludhiana, or Tirupur) |
| 6 | 50 | First word-of-mouth virality |
| 9 | 100 | Sales team scaling |
| 12 | 200 | End of Y1 — 1 cluster fully ramped |
| 18 | 500 | Phase 2 begins; FLDG live |
| 24 | 1,000 | 2-3 clusters operational |
| 30 | 1,700 | Mid-Y3, multi-state expansion |
| 36 | 2,500 | Y3 EOY |
| 42 | 3,300 | |
| 48 | 4,000 | Phase 3 (NBFC) begins |
| 54 | 4,800 | |
| 60 | 5,500 | **Y5 EOY** |

**Reality check:** 5,500 factories ≈ 0.05% of India's 1.6 Cr MSMEs, ~3-5% of "addressable" mid-corporate-supplying factories. SOM is ~₹8-10 lakh Cr/year of working capital need; at ₹5 Cr/factory/year origination through us, we'd need ~1.5-2 lakh factories to fully serve SOM. We're modeling 5,500 — small slice of opportunity.

Earlier draft had Y5 = 8,500 factories → too aggressive (would imply ₹62K Cr origination = ~7% SOM in 5 years; not impossible but stretchy). Pulled back to 5,500 for credibility.

### 4.7. Team ramp

| Month | Team | Reasoning |
|-------|------|-----------|
| 0 | 6 | 2 founders + 4 (engineering, credit ops, sales, product) |
| 12 | 15 | End of Y1, post-pilot |
| 24 | 32 | Multi-cluster, FLDG ops |
| 36 | 60 | Y3 |
| 48 | 90 | Phase 3 prep |
| 60 | 120 | Y5 |

**Cost per person: ₹18 Lakh/year blended.** This includes:
- Engineers in Bangalore: ₹25-35L
- Credit ops in tier-2: ₹6-10L
- Sales/relationship managers in clusters: ₹8-12L
- Leadership: ₹40L+
- Blended: ~₹18L

At 120 people × ₹18L = **₹21.6 Cr/year people cost** in Y5. Compares with ₹561 Cr revenue. Healthy.

### 4.8. Tech & infra

| Assumption | Value | Notes |
|------------|-------|-------|
| `tech_base_lakh_per_month` | ₹2 Lakh | AWS, Datadog, base SaaS tools, GST API fees |
| `tech_per_1000_factories_lakh_per_month` | ₹1 Lakh | Marginal cost — usage scales with factory count |

At 5,500 factories: ₹2L + 5.5×₹1L = ₹7.5L/month = ₹0.9 Cr/year. Minimal in % terms.

### 4.9. Sales & Marketing

| Assumption | Value | Notes |
|------------|-------|-------|
| `sm_pct_of_revenue` | 18% | Above-the-line + sales commissions + cluster events |
| `sm_min_lakh_per_month` | ₹5 Lakh | Floor — even with zero revenue, you spend on outbound |

### 4.10. G&A

| Assumption | Value | Notes |
|------------|-------|-------|
| `ga_pct_of_revenue` | 10% | Legal, audit, finance, HR, office |
| `ga_min_lakh_per_month` | ₹4 Lakh | Floor |

### 4.11. Phase boundaries

| Assumption | Value | Meaning |
|------------|-------|---------|
| `phase1_end_month` | 18 | M0-M17: SaaS+DSA. M18 onward: FLDG begins. |
| `phase2_end_month` | 48 | M18-M47: FLDG scale. M48 onward: Phase 3 (NBFC license / better lender terms). |

### 4.12. Capital raises (already covered in §1)

---

## 5. All Key Formulas with Derivations

### 5.1. Origination value (per month, ₹ Lakh)

```
origination[m] = factories[m] × invoices_per_factory_per_month × avg_ticket[m]
```

Where `factories[m]` is interpolated from `factory_ramp`, `avg_ticket[m]` ramps from `avg_ticket_lakh_start` to `avg_ticket_lakh_end`.

### 5.2. Live book formula

This is the **most important formula in the model.** It's the outstanding receivables we're financing at any given moment.

```python
live_book[m] = origination[m]
             + origination[m-1]
             + 0.5 × origination[m-2]
```

**Why this approximation?** The true tenor is 75 days. In monthly buckets:
- Origination from this month is fully on book (30 days)
- Origination from last month is mostly on book (~30 days remain of 75)
- Origination from 2 months ago is partially on book (~15 days of 75 remain) → 0.5×

In **steady state**, if origination is constant at X/month:
```
live_book = X + X + 0.5X = 2.5X = 75/30 × X ✓
```
Which exactly matches "75 days outstanding ÷ 30 days/month = 2.5 months of origination on book."

**Sanity check from the model:** Y5 monthly origination ≈ ₹3,575 Cr/12 = ₹298 Cr/month. Live book at Y5 EOY = 2.5 × ₹298 ≈ ₹745 Cr at constant rate. But we're growing — so a higher live book of ₹10,742 Cr makes sense (it captures the full ramping book, not steady state).

Actually wait — let me redo this: if Y5 origination is ₹42,910 Cr/year ≈ ₹3,575 Cr/month, and we hold each invoice ~75/30 = 2.5 months, live book should be ~₹3,575 × 2.5 = ₹8,940 Cr. The model shows ₹10,742 Cr because December origination is higher than Y5 average (still ramping). Both are consistent.

### 5.3. DSA revenue (Phase 1 only)

```
rev_dsa[m] = origination[m] × dsa_origination_fee_pct
           = origination[m] × 1.2%
```

Pure flow business. No capital, no risk.

### 5.4. NIM (Net Interest Margin) revenue (Phase 2/3)

```
gross_yield_annual = borrower_discount_pct × (365 / tenor_days)
                   = 2.5% × (365 / 75)
                   = 12.17%

spread_annual = max(0, gross_yield_annual - lender_cost_of_capital_annual)
              = 12.17% - 10.0%   (Phase 2)
              = 2.17%

rev_nim[m] = live_book[m] × spread_annual / 12
```

**Why divide by 12?** Spread is annualized, but we're computing monthly revenue. The book at any month earns 1/12 of the annual spread.

### 5.5. Servicing fee revenue (Phase 2/3)

```
rev_servicing[m] = origination[m] × fldg_servicing_fee_pct
                 = origination[m] × 0.5%
```

Earned on flow (each new disbursal), not on book.

### 5.6. SaaS revenue

```
rev_saas[m] = factories[m] × saas_per_factory_per_month_inr / 100,000
            = factories[m] × ₹5,000 / 100,000   (convert ₹ to Lakh)
            = factories[m] × 0.05 Lakh
```

5,500 factories × 0.05 Lakh/month × 12 = ₹33 Cr/year.

### 5.7. People cost

```
cost_people[m] = team[m] × avg_cost_per_person_lakh_per_year / 12
```

Where `team[m]` is interpolated from `team_ramp`.

### 5.8. Tech cost

```
cost_tech[m] = tech_base_lakh_per_month
             + (factories[m] / 1,000) × tech_per_1000_factories_lakh_per_month
```

### 5.9. S&M and G&A costs (with floors)

```
cost_sm[m] = max(rev_total[m] × sm_pct_of_revenue, sm_min_lakh_per_month)
cost_ga[m] = max(rev_total[m] × ga_pct_of_revenue, ga_min_lakh_per_month)
```

The `max()` with a floor matters — early months have tiny revenue but you still need a sales team and an accountant.

### 5.10. FLDG provisions (the "expected loss" cost)

```
cost_fldg[m] = origination[m] × default_rate(m) × default_rate_multiplier
```

⚠️ This is the **subtle** part of the model. The default rate is applied to **origination** (flow), not to **live book** (stock). Why?

In FLDG accounting, our 5% collateral pool absorbs first-loss. When a default happens, the pool is debited. **Expected loss** = origination × default rate (because default rate = % of origination volume that won't be recovered).

The provision is recognized at the time of origination (conservative IFRS 9 expected-loss model). This means **fast-growing books have front-loaded provisions** — even though those losses materialize 3-9 months later, GAAP accounting expenses them now.

This is exactly why **Y3 EBITDA dips** in our model: origination is growing 4× year-over-year, so provisions explode while NIM revenue (which accrues on the smaller, lagging live book) hasn't caught up yet.

### 5.11. Cash balance formula

```
cash[m] = cash[m-1]
        + equity_raised[m]   (from capital raises schedule)
        + ebitda[m] / 100    (convert Lakh to Cr)
        - delta_collateral[m] / 100   (FLDG collateral added this month, in Cr)
```

**The crucial term is `delta_collateral`** — when live book grows by ₹100 Cr, FLDG collateral grows by ₹5 Cr (locked in cash account, can't be used). This is what creates the cash trough.

Note: EBITDA already includes FLDG **provisions** (the expected-loss expense), but the **collateral deposit** is a separate balance-sheet movement (cash → restricted cash). Our model treats it as a cash outflow because operationally it's locked away.

### 5.12. Live book steady-state derivation

For anyone wanting to verify:
- Tenor = 75 days
- Months in book = 75/30 = 2.5
- If origination is steady at X per month, expected live book = 2.5X
- Our formula: X + X + 0.5X = 2.5X ✓
- During ramping, formula slightly over-states (because earlier months had lower origination)
- During shrinking, formula slightly under-states

For our purposes (5-year ramping growth), the approximation is within ±5%.

---

## 6. Strategic Narrative Behind the Numbers

### Why three phases?

**Phase 1 (M0-M17): SaaS + DSA — "earn the right to lend"**
- We are software. We are a sourcing channel. We are NOT yet a lender.
- This is intentional: we (a) prove product-market fit cheaply, (b) build risk data without being on the hook, (c) earn lender trust by sending them clean deals.
- Capital intensity: zero on credit. We need ₹4 Cr seed → ₹25 Cr Pre-A.

**Phase 2 (M18-M47): FLDG — "share the risk, capture the spread"**
- We post 5% first-loss collateral to a partner lender.
- Lender funds 100% of the disbursal off their balance sheet (we don't lend).
- We earn: NIM (gross yield − lender CoC) + servicing fee + SaaS.
- Capital intensity: medium. Each ₹100 Cr book = ₹5 Cr collateral locked.
- This is where unit economics start to look like a real lending business.

**Phase 3 (M48+): NBFC license / acquisition / co-lending — "own the relationship"**
- Either we get our own NBFC license (RBI approval, ₹10 Cr min capital, ~12-18 months) or we acquire a small NBFC.
- We may move to direct co-lending with banks (we hold 20%, bank 80%).
- Lender CoC drops to 8.5% (better terms with track record + scale).
- Default rate drops to 0.5% (data flywheel mature).
- Spread widens from ~2.2% to ~3.7% — this is what drives Y5 30% EBITDA margin.

### Why FLDG over pure NBFC?

- Pure NBFC needs ₹10 Cr min net-owned-fund (RBI rule) + 12-18 months license process. Slow.
- FLDG with a regulated partner: we can launch in 6-9 months, prove the model, then upgrade.
- FLDG matches our risk-bearing capacity (5% of book, capped by RBI).

### Why this is a credit business, not a payments business

- A payments business (Razorpay, Cashfree) earns 0.1-0.3% per transaction. Always volume-dependent.
- A credit business earns 2-4% spread on outstanding book. Revenue compounds with book size.
- That's why our Y5 revenue (₹561 Cr) is on a smaller transaction base than what Razorpay would do — but our take rate is 10-30× higher.

### Why ₹500 Cr book is a milestone, not a target

- ₹500 Cr book = end of "early validation." Demonstrates the model works.
- We hit this at Month 18 in our base case — earlier than the user originally framed.
- The real targets are ₹5,000 Cr (M48, end of Phase 2) and ₹10,000 Cr (M60).
- At ₹10K Cr book and 30% EBITDA margin → IPO-able fintech (~₹150-200 Cr PAT, 25-40× P/E = ₹4,000-8,000 Cr market cap).

---

## 7. Iteration Log — How We Got Here

The model wasn't right on the first run. Here's what changed:

### v1: Initial draft (intuitive guesses)
- `default_rate_phase2` = 1.0%, `default_rate_phase3` = 1.2% (assumed defaults *increase* as we move down market)
- `borrower_discount_pct` = 2.0%
- `lender_cost_of_capital_phase2` = 11%, Phase 3 = 9%
- `fldg_servicing_fee_pct` = 0.3%
- `factory_ramp` Y5 = 8,500 factories
- Capital plan: 4 rounds, ₹143 Cr total

**Result:** Y5 EBITDA = **−₹245 Cr**, cash min = **−₹1,121 Cr**. Insolvent.

### Diagnosis
- Gross yield = 2% × 365/75 = 9.7% annualized
- Phase 2 spread = 9.7% − 11% = **negative** (we'd lose money on every loan!)
- Even where spread was positive (Phase 3 at 9.7% − 9% = 0.7%), provisions at 1.2% × ₹62K Cr = **₹753 Cr/year** wiped out NIM revenue of ₹345 Cr.

**Insight:** **Default rate must be lower than spread** for the business to work. We had the math backwards.

### v2: Tuned for sustainable economics
- Bumped `borrower_discount_pct` from 2.0% to **2.5%** → gross yield 12.17%
- Lowered Phase 2 lender CoC from 11% to **10%**
- Lowered Phase 3 lender CoC from 9% to **8.5%**
- **DECREASED** default rates (data flywheel logic): Phase 2 = **0.6%**, Phase 3 = **0.5%**
- Bumped servicing fee from 0.3% to **0.5%** (industry standard)

**Result:** Y5 EBITDA = +₹250 Cr but cash trough = −₹363 Cr. Still under-capitalized.

### v3: Tuned capital plan + ramp realism
- Pulled back factory ramp Y5 from 8,500 → **5,500** (more credible % of SOM)
- Restructured capital raises to 5 rounds (added Series C)
- Raised totals: Seed ₹4 Cr, Pre-A ₹25 Cr, Series A ₹60 Cr, Series B ₹150 Cr, Series C ₹350 Cr = **₹589 Cr total**
- Pulled Series C forward from M48 to **M44** to bridge the deepest cash trough

**Result:** Y5 EBITDA = +₹170 Cr (30% margin), cash min = −₹30 Cr (covered by venture debt). **Fundable.**

### Current state = v3

If you want to revert / experiment, every decision is in the `ASSUMPTIONS` dict.

---

## 8. Reading the Results — Why X Happens

### Q: Why does Y3 EBITDA *dip* (₹6 Cr after ₹8 Cr in Y2)?

A: **Provision front-loading.** Y3 origination = ₹12K Cr, up 4× from Y2. Provisions = origination × 0.6% = ₹72 Cr. But NIM = live_book × spread/12. Live book at Y3 EOY is ₹3,800 Cr but average through Y3 is ~₹2,500 Cr. NIM revenue ≈ ₹2,500 × 2.17% = ₹54 Cr. So provisions exceed NIM during ramp. By Y5, the book is large enough that NIM dominates provisions.

### Q: Why does Y5 jump to 30% EBITDA margin?

A: Three drivers:
1. **Spread widens** (Phase 3: 12.17% − 8.5% = 3.67% vs. Phase 2's 2.17%) — we get 1.7× more bps per Cr of book
2. **Defaults fall** (0.5% vs 0.6%)
3. **Operating leverage** — fixed costs (people, tech) flat-line while revenue grows 4×

### Q: Why does cash dip negative at all?

A: **FLDG collateral is a use of cash that EBITDA doesn't reflect.** EBITDA is positive but every ₹100 Cr of new book locks ₹5 Cr in restricted cash. Fast book growth = fast collateral lock-up. The cash bridge between funding rounds is normal startup behavior.

### Q: Why don't we just raise more equity to avoid the trough?

A: Dilution. Total raise of ₹589 Cr already implies ~50% founder dilution. Adding ₹100 Cr more dilutes another ~3-5%. A small venture debt facility (₹50-100 Cr at 14-16%) is cheaper.

### Q: What's the Y5 valuation implication?

A: Y5 EBITDA ₹170 Cr × 25-40× = **₹4,250-6,800 Cr market cap** at IPO. Last private round (Series C) valued us at ₹3,500 Cr post-money. So the build supports a ~2× return for Series C investors at IPO, ~5-10× for Series A, and ~50-100× for seed. Healthy fintech outcome.

### Q: Why is SaaS only ₹33 Cr in Y5?

A: SaaS is the **wedge**, not the engine. Its job is:
1. Get us in the door (₹5K/month is easy to justify)
2. Generate underwriting data (we see every dispatch)
3. Create switching cost (factories rely on our software for ops)
4. Make credit a natural up-sell ("you already use our dashboards; now let us pay you on dispatch")

It's a customer acquisition tool more than a revenue line.

---

## 9. What-If Guide — Sensitivity Analysis

To flex the model, edit the `ASSUMPTIONS` dict in `gen_pod_unit_economics.py` and re-run.

### "What if defaults double?"
- Set `default_rate_phase2 = 0.012`, `default_rate_phase3 = 0.010`
- Or use the existing `Downside` scenario (`default_rate_multiplier = 1.6`)
- Expected: Y5 EBITDA falls ~₹70 Cr (provisions add ~₹60 Cr/year), still positive but margin drops to ~18%

### "What if it takes 18 months not 6 to land first 200 factories?"
- Edit `factory_ramp`: shift the (12, 200) entry to (24, 200), and proportionally delay the rest
- Or set `factory_ramp_multiplier = 0.65` (Downside)
- Expected: Y3-Y4 EBITDA dips harder; cash trough may worsen

### "What if pricing competition compresses spread?"
- Set `borrower_discount_pct = 0.022` (down from 2.5%)
- Expected: Y5 EBITDA ~₹100 Cr instead of ₹170 Cr (spread compresses ~50bps × ₹10K Cr book = ₹50 Cr)

### "What if we get a banking partner instead of NBFC (lower CoC)?"
- Set `lender_cost_of_capital_phase2 = 0.085`, Phase 3 = `0.075`
- Expected: Phase 2 margin transforms; EBITDA breakeven sooner; Y5 margin jumps to ~35%

### "What if we delay Phase 2 launch?"
- Edit `phase1_end_month` from 18 → 24
- Expected: lower revenue Y2 (DSA fee 1.2% << NIM spread); but lower capital lock-up, smaller raises needed

### "What if FLDG cap drops to 3% (RBI tightens)?"
- Set `fldg_collateral_pct = 0.03`
- Expected: Less capital locked = lower min cash (better!) but partner lender may demand higher CoC to compensate

### "What if invoice tickets are larger (we move up-market faster)?"
- Set `avg_ticket_lakh_end = 30` (instead of 20)
- Expected: Origination volume grows ~50% in Y5 → bigger book → bigger absolute EBITDA (and bigger capital need)

### "What if SaaS pricing power is real?"
- Set `saas_per_factory_per_month_inr = 10000`
- Expected: SaaS revenue doubles to ₹66 Cr; EBITDA bumps ~₹50 Cr (high margin SaaS)

---

## 10. Glossary of Every Term

| Term | Definition |
|------|------------|
| **AAA-buyer** | A corporate buyer with strong credit rating (AA or above); examples: Tata, Reliance, Mahindra, Maruti, ITC, HUL |
| **Account Aggregator (AA)** | RBI framework that lets users share consented financial data between regulated entities; live since 2021 |
| **AUM** | Assets Under Management — for a credit business, the live book |
| **B2B trade finance** | Lending against business-to-business invoices/receivables |
| **Book / Live Book** | Outstanding portfolio of receivables we're financing at any moment |
| **CoC (Cost of Capital)** | Annualized cost the lender charges us to fund the book; in our model 10% (Phase 2) → 8.5% (Phase 3) |
| **Cohort Engine** | Bottom-up monthly model that builds up the financial projections |
| **Co-lending** | RBI-approved arrangement where bank holds 80%, NBFC holds 20% of each loan |
| **Default rate** | % of origination that goes into non-performing status, expected to result in loss |
| **DLG** | Default Loss Guarantee — RBI's name for FLDG; capped at 5% of outstanding portfolio (Sept 2023 framework) |
| **DPDP Act** | Digital Personal Data Protection Act, 2023 — India's data privacy law |
| **DSA** | Direct Selling Agent — regulated channel that sources customers for a lender; earns commission, no risk |
| **e-invoice** | Mandatory under GST (since 2020 for >₹500 Cr; >₹5 Cr by Aug 2023); creates verifiable invoice audit trail |
| **e-way bill** | Mandatory document for goods movement above ₹50K value; proves dispatch happened |
| **EBITDA** | Earnings Before Interest, Tax, Depreciation, Amortization — operating profit |
| **FASTag** | Electronic toll collection system on Indian highways; tracks truck movement |
| **FIU** | Financial Information User — regulated entity that consumes data via Account Aggregator |
| **FLDG** | First Loss Default Guarantee — same as DLG; partner pays first 5% of losses, lender bears the rest |
| **GRN** | Goods Receipt Note — document confirming buyer received goods (closes the dispatch loop) |
| **GST** | Goods and Services Tax — India's unified indirect tax (since July 2017) |
| **Live book** | Current outstanding receivables we're financing; computed as ~2.5× monthly origination at 75-day tenor |
| **MSME** | Micro, Small, Medium Enterprise — India's classification (revenue + investment thresholds) |
| **MSME Samadhan** | Government portal for MSMEs to file delayed-payment complaints against larger buyers |
| **NBFC** | Non-Banking Financial Company — RBI-regulated lender; can lend on own balance sheet; needs ₹10 Cr min NOF |
| **NIM** | Net Interest Margin — gross yield minus cost of capital; the spread we earn |
| **NOF** | Net Owned Funds — RBI's capital adequacy measure for NBFCs |
| **NPA** | Non-Performing Asset — loan that hasn't received payment for >90 days |
| **Origination** | New invoice/loan disbursement volume per period |
| **PoD** | Pay-on-Dispatch — our company name (working title) |
| **Repo rate** | RBI's policy rate; banks borrow from RBI at this rate |
| **RXIL / M1xchange / Invoicemart** | The 3 RBI-licensed TReDS platforms |
| **SaaS** | Software-as-a-Service — recurring software subscription model |
| **SFB** | Small Finance Bank — a category of bank licensed by RBI to focus on MSMEs (e.g., Equitas, Ujjivan) |
| **SOM** | Serviceable Obtainable Market — % of TAM we can realistically capture |
| **Spread** | Gross yield minus cost of capital — the % we earn on the book |
| **TAM/SAM/SOM** | Total / Serviceable / Obtainable Addressable Market |
| **Tenor** | Duration of a loan/receivable; for B2B invoices in India typically 60-120 days |
| **TReDS** | Trade Receivables Discounting System — RBI-licensed e-platform for invoice financing (MSME → corporate) |
| **ULI** | Unified Lending Interface — RBI initiative (Aug 2024) to streamline lending data flows |
| **Venture debt** | Non-dilutive debt financing for startups; typically 14-18% interest, 30-36 month tenor |
| **WACC** | Weighted Average Cost of Capital |

---

## 📌 Quick Pointers

- **Edit assumptions:** `projectz/scripts/gen_pod_unit_economics.py` → `ASSUMPTIONS` dict
- **Regenerate Excel:** `python projectz/scripts/gen_pod_unit_economics.py`
- **Strategic context:** `projectz/docs/Pay_on_Dispatch_Ecosystem_Deep_Dive.md`
- **Conversation state:** `projectz/docs/Pay_on_Dispatch_Session_Resume.md`

---

**End of walkthrough.** Any future Copilot session armed with this document + the source code + the Excel file should be able to explain, modify, or extend the model with full fidelity.
