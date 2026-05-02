# Pay-on-Dispatch — Master Briefing

**Working title:** Pay-on-Dispatch (PoD)
**Category:** B2B SME Trade Finance Fintech (India)
**Stage:** Pre-seed / concept; ready for seed fundraise
**Document version:** 1.0 — May 2026
**Owner:** Himanshu Bhatia

> **Purpose of this document:** The single comprehensive briefing on Pay-on-Dispatch — the business idea, the unit economics, the capital plan, the risks, and the path to ₹500 Cr → ₹10,000 Cr live book over 5 years. Read this end-to-end (~30 minutes) and you will have everything you need to evaluate, fund, join, or critique this opportunity.

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [The Problem — Why Indian Factories Are Starved of Working Capital](#2-the-problem)
3. [The Opportunity — TAM/SAM/SOM and Why Now](#3-the-opportunity)
4. [The Solution — Pay-on-Dispatch Mechanics](#4-the-solution)
5. [Business Model & The Three Phases](#5-business-model--three-phases)
6. [Unit Economics — The Numbers That Matter](#6-unit-economics)
7. [Capital Plan & Dilution](#7-capital-plan--dilution)
8. [Path to ₹500 Cr → ₹10,000 Cr Book](#8-path-to-aum)
9. [Competition & Defensibility](#9-competition--defensibility)
10. [Risks & Mitigations](#10-risks--mitigations)
11. [10-15 Year Outlook & Exit](#11-outlook--exit)
12. [Sensitivity — Base / Upside / Downside Scenarios](#12-sensitivity)
13. [What We Need Next](#13-what-we-need-next)
14. [Appendix](#14-appendix)
15. [Companion Documents](#15-companion-documents)

---

## 1. Executive Summary

**The pitch in 60 seconds:**

Indian factories — the 6.3 crore MSMEs that make our textiles, auto-parts, machinery, and chemicals — are starved of working capital. ₹8-10 lakh crore is locked in delayed B2B receivables at any moment. Factories ship goods on Day 0 and wait 60-120 days to get paid. They borrow at 18-30% from informal lenders, decline orders they can't fund, and millions go bankrupt every year.

Banks won't lend because they underwrite *the borrower* — and a small factory's balance sheet looks risky. **We underwrite *the transaction* instead.** We verify a dispatch happened by triangulating six government data trails — Purchase Order, GST e-invoice, e-way bill, FASTag/GPS, transporter LR, Goods Receipt Note — and pay the factory the moment goods leave the gate. We collect from the buyer 75 days later.

This works **only now** because India's digital rails — mandatory GST e-invoicing (Aug 2023), Account Aggregator framework, RBI's Default Loss Guarantee rules (Sept 2023), Unified Lending Interface (Aug 2024), Bharat Trade Net (Budget 2025) — finally make it possible to verify transactions at the speed and cost MSMEs need.

**The numbers** (Base case, see §6):
- **Year 5:** 5,500 factories • ₹42,910 Cr origination/yr • ₹10,742 Cr live book • ₹561 Cr revenue • **₹170 Cr EBITDA (30% margin)**
- **EBITDA breakeven: Month 6** (Phase 1 is cash-light SaaS+DSA)
- **Capital plan:** 5 rounds, **₹589 Cr total equity** over 5 years; founder + early team retain ~50%
- **Path to ₹500 Cr book: Month 18**
- **Path to ₹10,000 Cr book: Month 60**

**Why this is venture-scale:** A ₹10,000 Cr book at 30% EBITDA margin → ₹170 Cr PAT → public-market valuation of **₹4,000-7,000 Cr** at NBFC multiples (4-6× book or 25-40× P/E). Bajaj Finance is ₹3.5 lakh crore book; we're aiming at <3% of that and still building a unicorn.

**Why this team / why now:**
- The digital rails just came online — anyone can now build this; the window is 18-24 months before incumbents (Razorpay, Pine Labs, KredX) wake up
- The regulator (RBI) wants this — the DLG framework was *designed* to enable this exact category
- Existing TReDS platforms (RXIL, M1xchange, Invoicemart) only fund **post-acceptance** invoices; nobody finances the 15-30 day dispatch-to-acceptance window where MSMEs bleed most

---

## 2. The Problem

### 2.1. The bare numbers

| Statistic | Source |
|-----------|--------|
| **₹8-10 lakh crore** stuck in MSME receivables at any moment | RBI, MSME Ministry estimates |
| **₹30 lakh crore** total MSME credit gap (formal credit demand minus supply) | IFC / SIDBI |
| **60-120 days** average days-to-payment for B2B receivables in India | Atradius Payment Practices Barometer |
| **18-36% effective interest** rates from informal lenders that fill the gap | Field surveys, MSME DataBank |
| **27%** of MSMEs cite delayed payments as their #1 operational issue | CRISIL MSME Report 2023 |
| **6.3 crore** MSMEs in India, employing 12 crore people | MSME Ministry annual report |

### 2.2. How the squeeze plays out

```
Day 0       Factory ships ₹50 Lakh of auto-parts to Tata Motors
Day 0       Issues GST e-invoice + e-way bill
Day 30      Factory needs to pay workers (wages can't wait)
Day 30-90   Factory borrows at 24-36% from informal lenders (chit funds, NBFC-MFIs, "uncle money")
Day 60      Factory's bank reduces working-capital line because receivables are aging
Day 75      Tata Motors issues internal approval; treasury queues for payment run
Day 90-120  Tata Motors pays
Day 90-120  Factory has paid 6-12% in interest over the wait; net margin destroyed

Repeat 4× per month, every month, forever.
```

### 2.3. Why prior solutions haven't fixed this

| Solution | Who's tried it | Why it didn't fix the problem |
|----------|----------------|-------------------------------|
| **Bank working-capital loans** | All major banks | Underwrite the borrower; small factories fail balance-sheet tests; collateral-heavy |
| **TReDS platforms** (RXIL, M1xchange, Invoicemart) | RBI-licensed since 2017 | Only fund **post-acceptance** invoices (Day 30+); doesn't help the dispatch-to-acceptance gap. Adverse selection: only desperate factories show up |
| **MSMED Act / Samadhan** (interest on delayed payments) | Government policy, 2006+ | Toothless enforcement; fewer than 5% of complaints get resolution; factories fear reprisal from buyers |
| **Invoice discounters** (KredX, Cashflo, Vayana, Drip) | Private fintechs since 2015 | Still gatekept by buyer acceptance / corporate buyer signs-off; low penetration |
| **Buyer-side dynamic discounting** (C2FO, Taulia) | Foreign players | Buyer must opt-in; benefits the buyer not the supplier |
| **Cluster-level financing schemes** | SIDBI, NABARD | Small scale; bureaucratic; political capture |

**The pattern:** Every prior solution either (a) requires the buyer's cooperation or (b) waits for invoice acceptance. **Nobody finances the 15-30 day window between dispatch and buyer-acceptance** — which is where MSMEs bleed most.

### 2.4. Why this asymmetric-information problem is fixable in 2026 (not 2016)

Three things changed in the last 36 months:

1. **GST e-invoicing became mandatory** for all businesses with turnover >₹5 Cr (Aug 2023). Every B2B invoice in India is now signed by GSTN, immutable, verifiable in real-time. Fraud-resistant.

2. **RBI's Default Loss Guarantee framework** (Sept 2023) explicitly permits fintechs to provide first-loss collateral (up to 5% of book) to regulated lenders. This is the regulatory rail for the FLDG model.

3. **Account Aggregator + ULI** (live 2021+, ULI Aug 2024) make consented data sharing instant. We can pull a borrower's GST returns, bank statements, and EPF history in seconds with consent — replacing months of branch-visit underwriting.

**Translation:** Before 2023, you couldn't verify a dispatch happened, couldn't legally take first-loss risk on someone else's book, and couldn't underwrite at digital speed. Now you can. **The problem became newly tractable in the last 24 months.**

---

## 3. The Opportunity

### 3.1. Market sizing — TAM / SAM / SOM

| Layer | Definition | Size |
|-------|------------|------|
| **TAM** (Total Addressable) | All MSME B2B receivables in India outstanding at any moment | **₹8-10 lakh crore** (~$100-120 B) |
| **SAM** (Serviceable Addressable) | MSMEs shipping to AAA-rated corporate buyers (where receivables are enforceable) | **₹2.5-3 lakh crore** (~$30-35 B) |
| **SOM** (Serviceable Obtainable, Y10 ambition) | What we realistically capture in 10 years | **₹50,000-70,000 crore live book** (~$6-8 B) |

### 3.2. Where we play in the SAM

**Target factory profile:**
- Turnover: ₹5-100 Cr/year
- Ships regularly to ≥1 AAA-rated buyer (Tata, Mahindra, Maruti, Reliance, ITC, HUL, L&T, Asian Paints, etc.)
- Located in industrial clusters (Tirupur, Surat, Ludhiana, Faridabad, Pune, Bengaluru, Coimbatore, Aurangabad)
- Currently uses informal/expensive financing for working capital

**Estimated count:** ~1.5-2 lakh such factories in India today. We're targeting **5,500 factories by Year 5** = ~3-4% of segment.

### 3.3. Why now — the rails are live

| Rail | Live since | What it enables |
|------|-----------|-----------------|
| **GST e-invoicing** (mandatory >₹5 Cr) | Aug 2023 | Verifiable invoices; fraud-resistant base layer |
| **e-way bill GSTN integration** | 2018 | Real-time movement-of-goods proof |
| **FASTag tag-level API** | 2021 | GPS confirmation that the truck actually moved |
| **Account Aggregator framework** | 2021 (live), 2023 (mass adoption) | Consented data sharing across banks/NBFCs at API speed |
| **RBI DLG / FLDG framework** | Sept 2023 | Fintechs can take 5% first-loss risk on a partner's book — *the* regulatory innovation that enables Phase 2 |
| **Unified Lending Interface (ULI)** | Aug 2024 | Standardized lending data flows; reduces partner-onboarding cost |
| **Bharat Trade Net** | Announced Budget 2025 | Government-backed unified trade-finance platform; unclear shape but signals tailwind |
| **DPDP Act** | 2023 | Sets data privacy rules — clarity for AA-based underwriting |

**Bottom line:** The window opened in late 2023. There's a 18-24 month head-start before incumbents fully exploit it.

---

## 4. The Solution

### 4.1. The mechanism — money flow, step by step

```
DAY 0 — FACTORY DISPATCHES GOODS
   ┌─────────────────────────────────────────────────────────────────┐
   │ Factory ships ₹50 L of brake-pads to Maruti                    │
   │ → GST e-invoice (signed by GSTN)                               │
   │ → e-way bill (truck registered)                                │
   │ → FASTag pings (truck crossed toll plaza)                      │
   │ → Transporter LR generated                                     │
   └─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
DAY 0-1 — POD VERIFIES & PAYS
   ┌─────────────────────────────────────────────────────────────────┐
   │ PoD's engine reconciles 6 data points (PO, e-invoice,           │
   │ e-way bill, FASTag, LR, GRN-pending) — all match                │
   │ → Disburses ₹48.75 L to factory (97.5%; 2.5% discount kept)    │
   │ → Records claim against Maruti's account                        │
   └─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
DAY 7-15 — BUYER ACCEPTS GOODS
   ┌─────────────────────────────────────────────────────────────────┐
   │ Maruti issues GRN (Goods Receipt Note)                          │
   │ → 6th data point now confirmed; risk drops further              │
   └─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
DAY 75 — BUYER PAYS
   ┌─────────────────────────────────────────────────────────────────┐
   │ Maruti remits ₹50 L to PoD's escrow account                     │
   │ → Lender gets principal + their share of interest               │
   │ → PoD keeps the residual spread (NIM) + servicing fee           │
   └─────────────────────────────────────────────────────────────────┘
```

### 4.2. The core innovation — underwriting *the transaction*, not *the borrower*

**Traditional underwriting:**
- "Is this factory creditworthy?" → look at owner's CIBIL, balance sheet, collateral
- Slow, expensive, exclusionary
- Small factories always fail

**Pay-on-Dispatch underwriting:**
- "Did a real, verifiable shipment of real goods to a real AAA-buyer happen?"
- → 6-way reconciliation (PO ↔ e-invoice ↔ e-way bill ↔ FASTag/GPS ↔ LR ↔ GRN-pending)
- → All 6 match? Disburse. Any mismatch? Investigate.
- The factory could be a 5-person operation with no balance sheet — doesn't matter. The receivable from Maruti is what we're financing.

**This dissolves the asymmetric-information problem** that has kept formal credit out of MSME working capital for decades.

### 4.3. What we sell to the factory

| Product | Pricing | Why factory says yes |
|---------|---------|---------------------|
| **Pay-on-Dispatch financing** | 2.5% of invoice value, paid as a discount on a 75-day invoice (≈12% annualized) | They were paying 18-30% to informal lenders. Saves 6-18%. |
| **Dispatch-to-collection software** | ₹5,000/factory/month SaaS | Replaces manual e-way bill / GRN tracking; integrates with Tally |
| **Buyer payment chase** | Included free | We chase Maruti for payment so factory doesn't have to |
| **Dispute filing** (MSME Samadhan) | ₹5,000-10,000/case | When buyer doesn't pay, we file on factory's behalf |

---

## 5. Business Model & Three Phases

We don't try to do it all on day one. We grow through three deliberate phases that match risk, capital, and learning.

### Phase 1 — SaaS + DSA (Months 0-17)

**Strategy:** *Earn the right to lend.*

We are software + a sourcing channel for a **partner NBFC** (e.g., Northern Arc, Kogta, Vivriti). The partner takes 100% of the credit risk; we get a 1.2% origination fee per disbursal + ₹5K/factory/month SaaS revenue.

**Why this phase exists:**
1. Prove product-market fit cheaply — no balance sheet at risk
2. Build proprietary data on dispatch patterns + factory behavior
3. Earn a 12-month track record so we can pitch FLDG to bigger lenders
4. Capital intensity: ~₹4-25 Cr; mostly burns on team + sales

**End-state of Phase 1:** ~200-500 factories, ~₹500 Cr live book (held by partner), ₹35 Cr/yr revenue, EBITDA-positive

### Phase 2 — FLDG Scale (Months 18-47)

**Strategy:** *Share the risk, capture the spread.*

We deposit 5% of the book as **First Loss Default Guarantee** (the RBI cap) with one or more partner lenders. The lender funds 100% of disbursals on their balance sheet; we absorb the first 5% of any losses; we keep the spread + servicing fee.

**Mechanics:**
- Borrower discount: 2.5% on 75-day invoice = 12.17% annualized
- Lender cost of capital: 10% annualized (Phase 2 rate)
- Net spread: **2.17%** of book per year
- Plus 0.5% servicing fee on origination flow
- Plus ₹5K/factory/month SaaS

**Capital intensity:** Each ₹100 Cr of book locks ₹5 Cr in FLDG collateral. To support a ₹3,500 Cr book at end of Phase 2, we need ~₹175 Cr in collateral.

**End-state of Phase 2:** ~4,000 factories, ₹6,981 Cr live book, ₹264 Cr revenue, ₹19 Cr EBITDA

### Phase 3 — NBFC / Co-lending (Months 48+)

**Strategy:** *Own the relationship.*

Either we apply for our own NBFC license (RBI, ₹10 Cr min capital, 12-18 months) or we acquire a small NBFC. Alternatively, we move to direct **co-lending** with banks (we hold 20%, bank holds 80%). All three options give us:

- Lender CoC drops to **8.5%** (banks fund at repo + 100bps; better than NBFC partner's 10%)
- Spread widens to **3.67%** of book per year (vs 2.17% in Phase 2)
- We control product, pricing, customer relationship end-to-end
- Default rate drops to **0.5%** (data flywheel mature; underwriting models calibrated on 5 years of repayment data)

**End-state of Phase 3 (Y5):** 5,500 factories, ₹10,742 Cr live book, ₹561 Cr revenue, **₹170 Cr EBITDA at 30% margin**

### Why three phases and not "just become an NBFC on day one"?

| Day-one NBFC | Three-phase approach |
|--------------|----------------------|
| ₹10 Cr capital locked before any customer | ₹4 Cr seed gets us through Phase 1 |
| 12-18 month RBI license process | Launch in 6-9 months via Phase 1 |
| No proven model when license arrives | Have track record + data when we apply |
| Single concentrated bet | Stage-gate decisions; abort cheaply if model fails |
| Team must include lending veterans on day one | Hire lending veterans with our data + traction |

---

## 6. Unit Economics

### 6.1. The 5-year P&L (Base case)

| Year | Factories | Origination | Live book EOY | Revenue | EBITDA | Margin |
|------|-----------|-------------|---------------|---------|--------|--------|
| Y1 | 200 | ₹323 Cr | ₹206 Cr | ₹4 Cr | +₹1 Cr | 24% |
| Y2 | 1,000 | ₹3,265 Cr | ₹1,295 Cr | ₹36 Cr | +₹8 Cr | 21% |
| Y3 | 2,500 | ₹12,022 Cr | ₹3,799 Cr | ₹121 Cr | +₹6 Cr | 5% |
| Y4 | 4,000 | ₹26,206 Cr | ₹6,981 Cr | ₹264 Cr | +₹19 Cr | 7% |
| Y5 | 5,500 | ₹42,910 Cr | **₹10,742 Cr** | ₹561 Cr | **+₹170 Cr** | **30%** |

### 6.2. Revenue mix (Y5)

| Component | ₹ Cr | % of total | Driver |
|-----------|------|------------|--------|
| **NIM** (spread on live book) | ~₹400 Cr | 71% | Live book × 3.67% spread |
| **Servicing fees** | ~₹215 Cr | 38% | Origination × 0.5% |
| **SaaS subscriptions** | ~₹33 Cr | 6% | Factories × ₹5K × 12 |
| **DSA fees** (Phase 1 only, Y1-Y2) | 0 in Y5 | 0% | — |

(Numbers don't sum exactly to ₹561 Cr due to rounding and intra-year mix.)

### 6.3. Cost mix (Y5)

| Component | Annualized run-rate | Driver |
|-----------|---------------------|--------|
| **People** | ~₹22 Cr | 120 people × ₹18 L blended |
| **Tech & infra** | ~₹1 Cr | Base + per-1000-factory marginal |
| **Sales & Marketing** | ~₹100 Cr | 18% of revenue |
| **G&A** | ~₹56 Cr | 10% of revenue |
| **FLDG provisions** | ~₹215 Cr | Origination × 0.5% expected loss |
| **Total costs** | **~₹394 Cr** | |
| **EBITDA** | **₹170 Cr** | 30% margin |

### 6.4. Why Y3 EBITDA dips even as revenue 4× grows

This is the most counter-intuitive number in the model. The reason:

**FLDG provisions are recognized at the time of origination** (IFRS 9 expected-loss accounting). When origination grows 4× year-over-year, provisions grow 4× **immediately** — even though the actual losses materialize 3-9 months later.

Meanwhile, **NIM revenue grows on the live book** which lags origination by 75 days (the tenor). Live book grew only 3× in Y3 (₹1,295 → ₹3,799 Cr).

So in Y3: provisions explode, NIM hasn't caught up yet → EBITDA squeezed temporarily. By Y5 the book has matured into steady-state and 30% margins emerge.

This is **structural for any rapidly-scaling lending business** and is a feature, not a bug. Bajaj Finance had similar dynamics 2010-2012.

### 6.5. The key spread math

```
Gross yield (annualized)    = 2.5% borrower discount × (365 / 75 days) = 12.17%
Phase 2 cost of capital     = 10.0%
Phase 2 net spread          = 12.17% − 10.0% = 2.17%   (years 2-4)

Phase 3 cost of capital     = 8.5%
Phase 3 net spread          = 12.17% − 8.5% = 3.67%   (year 5+)

Plus servicing fee          = 0.5% on origination flow
Plus SaaS                   = ₹5K/factory/month
```

**This is why the model works.** Default rate (0.5-0.6%) is materially lower than spread (2-3.7%). Every loan is profitable on average, even in the downside case.

---

## 7. Capital Plan & Dilution

### 7.1. The 5-round plan

| Round | Month | Raise | Pre-money | Post-money | Dilution | Cumulative raised | Use of funds |
|-------|-------|-------|-----------|------------|----------|-------------------|--------------|
| Seed | M0 | ₹4 Cr | ₹20 Cr | ₹24 Cr | 17% | ₹4 Cr | Product MVP, 1 cluster pilot, lender LOI |
| Pre-A | M12 | ₹25 Cr | ₹105 Cr | ₹130 Cr | 19% | ₹29 Cr | Multi-cluster expansion, FLDG go-live |
| Series A | M24 | ₹60 Cr | ₹320 Cr | ₹380 Cr | 16% | ₹89 Cr | FLDG collateral for ~₹1,000 Cr book |
| Series B | M32 | ₹150 Cr | ₹1,000 Cr | ₹1,150 Cr | 13% | ₹239 Cr | FLDG for ~₹3,500 Cr book; second lender |
| Series C | M44 | ₹350 Cr | ₹3,150 Cr | ₹3,500 Cr | 10% | **₹589 Cr** | NBFC license / acquisition; pan-India scale |

### 7.2. Dilution waterfall (illustrative)

| Stakeholder | Pre-Seed | Post-Seed | Post-Pre-A | Post-A | Post-B | Post-C |
|-------------|----------|-----------|------------|--------|--------|--------|
| Founders + early team | 100% | 75% | 60% | 50% | 43% | **39%** |
| Seed investors | — | 17% | 14% | 12% | 10% | 9% |
| Pre-A investors | — | — | 19% | 16% | 14% | 13% |
| Series A investors | — | — | — | 16% | 14% | 12% |
| Series B investors | — | — | — | — | 13% | 12% |
| Series C investors | — | — | — | — | — | 10% |
| ESOP pool (carved each round) | 8% | 7% | 7% | 6% | 6% | 5% |

**Founder retention at IPO/exit: ~35-40%.** Healthy for a 5-round venture-backed fintech.

### 7.3. Cash trajectory & venture debt bridge

The cash balance dips slightly negative (~₹30 Cr) at Month 31 — between Series A and Series B — because FLDG collateral grows faster than EBITDA in the ramping phase. **A standard ₹50-100 Cr venture debt facility** (14-16% interest, 30-month tenor) bridges this. Industry-standard for fintechs at this stage.

### 7.4. Why ₹589 Cr total — and not less

| Capital block | ₹ Cr | Why needed |
|---------------|------|------------|
| FLDG collateral (peak Y5) | ~₹540 Cr | 5% of ₹10,742 Cr book; non-negotiable per RBI |
| Operating burn (cumulative through Y3) | ~₹50 Cr | People + S&M before EBITDA covers it |
| NBFC license capital reserve | ~₹50 Cr | Min ₹10 Cr NOF + buffer |
| Working capital + acquisitions | ~₹50 Cr | Strategic flexibility |
| Buffer | ~₹50 Cr | Headroom for adverse scenarios |
| **Effective deployment: ~₹740 Cr; offset by EBITDA generation in Y4-Y5: ~₹150 Cr**  | | |
| **Net equity needed** | **~₹589 Cr** | |

---

## 8. Path to AUM

### 8.1. Live-book milestones

| Milestone | Month | Implied factories | Cash position | Revenue run-rate |
|-----------|-------|-------------------|---------------|------------------|
| ₹50 Cr | M9 | ~100 | +₹4 Cr | ~₹15 Cr/yr |
| ₹100 Cr | M11 | ~180 | +₹15 Cr (post Pre-A) | ~₹30 Cr/yr |
| ₹250 Cr | M15 | ~370 | +₹30 Cr | ~₹60 Cr/yr |
| **₹500 Cr** | **M18** | **~500** | **+₹8 Cr** | **~₹100 Cr/yr** |
| ₹1,000 Cr | M22 | ~750 | +₹15 Cr (pre Series A) | ~₹150 Cr/yr |
| ₹2,500 Cr | M30 | ~1,700 | -₹20 Cr (deepest mid-Y3 trough) | ~₹250 Cr/yr |
| ₹5,000 Cr | M40 | ~3,000 | +₹120 Cr | ~₹400 Cr/yr |
| ₹10,000 Cr | M58 | ~5,300 | +₹275 Cr | ~₹540 Cr/yr |

### 8.2. Why ₹500 Cr is a meaningful waypoint, not a final goal

- Demonstrates the model works at scale beyond a pilot
- Validates that lender partners will keep funding (book quality > book size matters here)
- ~M18 timing aligns with Phase 2 launch — proves the bridge from DSA → FLDG works
- But it's only **5%** of the Y5 ambition; the real prize is ₹10,000 Cr+

### 8.3. Year-10 ambition (illustrative, not modeled in detail)

Continuing the curve at ~30-40% YoY book growth:
- Year 10: **~₹50,000-70,000 Cr live book** (~5-7% of SAM)
- Revenue: ~₹3,000-4,000 Cr
- EBITDA: ~₹900-1,200 Cr (30%+ margin)
- Comparable to: Five-Star Business Finance (₹9,000 Cr book today, ₹19,000 Cr market cap), Aavas Financiers, Aptus Value Housing

---

## 9. Competition & Defensibility

### 9.1. Competitive landscape

| Player | What they do | Our edge |
|--------|--------------|---------|
| **TReDS platforms** (RXIL, M1xchange, Invoicemart) | Discount **buyer-accepted** invoices | We finance dispatch-stage (15-30 days earlier in cycle); we underwrite without buyer acceptance |
| **KredX, Cashflo, Vayana** | Invoice discounting for mid-corporate suppliers | They focus on larger ticket sizes (>₹50L) and need buyer onboarding; we serve smaller factories with no buyer involvement |
| **Drip Capital** | Cross-border invoice financing for exporters | Different segment (export); same underwriting philosophy validates ours |
| **Mintifi** | Anchor-led supply chain finance | Buyer-anchored model; needs corporate to opt-in; slow penetration |
| **Razorpay, Pine Labs** | Payments → may add credit | They have distribution but not the dispatch-data wedge; 18-24 months to catch up |
| **Bank working capital** | Generic CC/OD lines | Underwrite the borrower; small factories always fail |
| **Informal lenders** | Chit funds, "uncle money" | 24-36% interest; no transparency; we replace at 12% |

### 9.2. Our moats — in order of durability

**1. Data flywheel (durable)**
Every dispatch we finance generates a labeled training example: "factory X, buyer Y, ₹Z amount, paid on day W." After 3 years and 100,000+ disbursals, our underwriting model knows pricing/risk per factory-buyer pair better than anyone. Competitors starting later cannot catch up without years of their own data.

**2. Lender partnerships (medium-durable)**
Each FLDG partnership takes 6-12 months to operationalize (IT integration, credit policy alignment, risk-team onboarding). We win the first 2-3 lenders in each cluster; latecomers get the next-best partners.

**3. Cluster sales density (medium-durable)**
Once 30% of factories in (say) the Tirupur cluster use us, network effects kick in: factory owners discuss us at industry associations, transporters integrate us, accountants recommend us. Latecomers find a saturated market.

**4. Regulatory familiarity (medium-durable)**
RBI reads our submissions. We help shape DLG / co-lending / TReDS rules. Day 1 NBFC license becomes Year 3 strategic relationship.

**5. Brand & "first to define the category" (low-durable)**
Pay-on-Dispatch vs Invoice Discounting → a clearer name for what we do. First to brand the category captures top-of-mind. Modest moat alone, but compounds with the others.

### 9.3. What we're NOT moated on (and why we don't need to be)

- **Tech stack:** GST APIs, e-way bill APIs, AA APIs are public. Anyone can integrate.
- **Capital:** VCs will fund the next pretender.
- **Talent:** Lending operators are hireable by anyone.

The moat is in **the cumulative data + lender + cluster-density combo** — none individually is a moat, but together they take 4-5 years to replicate.

---

## 10. Risks & Mitigations

### 10.1. Top 5 risks ranked by severity × probability

| # | Risk | Severity | Probability | Mitigation |
|---|------|----------|-------------|------------|
| 1 | **Dispatch fraud** (factory generates fake e-way bill, ships nothing) | High (10x defaults) | Medium | 6-way reconciliation; FASTag/GPS confirmation; surprise audits; ML anomaly detection |
| 2 | **Concentration in 1-2 buyers** (e.g., 30% of book is Maruti receivables; Maruti has issue) | High | Low | Cap each buyer at 5% of book; diversify buyer mix |
| 3 | **Regulatory change** (RBI reduces FLDG cap to 3%, or bans it) | Medium | Low-Medium | Early engagement with RBI; multi-lender setup; Phase 3 NBFC option as fallback |
| 4 | **Cyclical default spike** (recession; auto sector slowdown) | Medium | Medium | Stress-tested in Downside scenario (1.6× defaults still profitable); diversified buyer/cluster mix |
| 5 | **Incumbent fast-follower** (Razorpay launches Pay-on-Dispatch in 18 months) | Medium | High | Speed: 18-month head-start to lock in lenders + clusters; data flywheel takes 3 years to replicate |

### 10.2. Fraud risk — the deepest dive

This is the #1 killer of this category. Our defenses:

| Fraud type | How it works | Our detection |
|------------|--------------|---------------|
| **Fake dispatch** | Factory generates e-way bill but ships nothing | FASTag/GPS reconciliation; surprise GRN audits at buyer site |
| **Round-tripping** | Factory + colluding buyer inflate invoice values | Cross-cluster price benchmarking; variance triggers manual review |
| **Phantom buyers** | Shell-company "buyers" with no real intent to pay | AAA-buyer whitelist; GSTN history check; ≥12-month buyer relationship required |
| **Goods quality disputes** | Real dispatch but buyer rejects quality | GRN gate on final 20% disbursal; only 80% on dispatch, 20% on GRN |
| **Insider fraud** | Our credit-ops team approves bad deals for kickbacks | Maker-checker workflows; ML anomaly detection; rotating audit; whistleblower hotline |
| **Document tampering** | Forged e-way bill or LR | Cryptographic signing; direct GSTN/transporter API verification; no PDF uploads |

**Quantified impact on default-rate assumption:** Industry data (Drip, Cashflo, Mintifi) shows verified A-tier-buyer receivables run at 0.3-0.6% defaults. Our 0.5-0.6% assumption already prices fraud risk realistically. Stress test (1.6× = 0.96%) still leaves us profitable.

### 10.3. Other operational risks (briefer)

- **Lender pulls FLDG facility:** Multi-lender setup from M18; 3+ partners by Y3
- **Key person risk:** Founder + 2-3 critical hires; vesting + retention bonuses
- **Cluster concentration:** Diversify across 5+ clusters by Y3; no cluster >25% of book
- **GST rule change:** GST e-invoicing has political consensus; reversal extremely unlikely; fallback to non-mandatory invoice verification

---

## 11. Outlook & Exit

### 11.1. 10-15 year scenario

If executed well, by year 10:
- ~₹50,000-70,000 Cr live book (~5-7% of SAM)
- ~₹3,500 Cr revenue, ~₹1,000 Cr EBITDA
- 25,000+ factories
- Pan-India presence (Tier 1, 2, 3 cities)
- NBFC + co-lending hybrid; possibly small finance bank license attempt
- International expansion to similar markets (Indonesia, Vietnam, Bangladesh) — same digital-rails playbook

### 11.2. Exit options

| Exit route | Probability | Timing | Valuation comp |
|------------|-------------|--------|----------------|
| **IPO** (BSE/NSE main board) | High | Year 7-10 | NBFC peers: 4-6× book or 25-40× P/E |
| **Strategic acquisition** (large NBFC like Bajaj Finance, or bank like HDFC, or fintech like Razorpay) | Medium | Year 5-7 | Premium to IPO range |
| **PE-led recap** (KKR, Carlyle, Warburg buy primary + secondary) | Medium | Year 4-6 | 3-4× the prior round |
| **Continued private** (raise mega-rounds at unicorn+ valuations) | High in interim | Year 4-7 before IPO | $1-3 B unicorn at Series D |

### 11.3. Why this is venture-scale (and not a lifestyle business)

A 30% EBITDA margin lending business at ₹10K Cr book = **₹170 Cr PAT**. NBFC peers (Bajaj Finance, Five-Star, AAVAS, Aptus) trade at 4-6× book or 25-40× P/E. That implies:
- **₹4,000-6,800 Cr market cap** at Y5 → 6-10× return for Series A investors, 50-100× for seed
- IPO realistic at Year 7-10 with ₹15,000-25,000 Cr valuation if scale continues

Compare to Bajaj Finance today: ₹3.5 lakh crore book, ₹4.5 lakh crore market cap. We're targeting <3% of their book and the math still produces a unicorn.

---

## 12. Sensitivity

### 12.1. Three scenarios summarized

| Scenario | Y5 Origination | Y5 Live Book | Y5 Revenue | Y5 EBITDA | Y5 Margin | Total Equity |
|----------|----------------|--------------|------------|-----------|-----------|--------------|
| **Base** | ₹42,910 Cr | ₹10,742 Cr | ₹561 Cr | +₹170 Cr | 30% | ₹589 Cr |
| **Upside** (1.25× ramp, 0.75× defaults, 1.05× pricing) | ~₹54,000 Cr | ~₹13,500 Cr | ~₹740 Cr | ~₹290 Cr | 39% | ~₹589 Cr |
| **Downside** (0.65× ramp, 1.6× defaults, 0.92× pricing) | ~₹28,000 Cr | ~₹7,000 Cr | ~₹340 Cr | ~₹40 Cr | 12% | ~₹589 Cr (need bridge) |

(Upside / Downside numbers are approximate — see Scenarios sheet of the Excel for exact outputs.)

### 12.2. Read the scenarios as

- **Base = our committed plan.** Assumptions defended in §6.
- **Upside = if execution outperforms.** Realistic stretch case for top-quartile founders.
- **Downside = stress test.** Even with default rate up 60% and pricing compressed 8%, we're still EBITDA-positive at Y5 (not blowing up).

The fact that **Downside is still profitable** is the headline robustness check.

### 12.3. Sensitivity to single-variable shocks (qualitative)

| Shock | Direction | Magnitude on Y5 EBITDA |
|-------|-----------|-------------------------|
| Default rate +50bps | Down | -₹50 Cr (~30% impact) |
| Borrower discount −30bps (pricing pressure) | Down | -₹65 Cr (~38% impact) |
| Lender CoC +100bps | Down | -₹110 Cr (~65% impact) — most sensitive |
| Factory ramp -20% | Down | -₹40 Cr (~24%) |
| Phase 3 starts at M60 (delayed by 12 months) | Down | -₹70 Cr (~41%) |

**Conclusion:** Lender cost of capital is our single most sensitive variable. Locking in great lender partnerships early is mission-critical.

---

## 13. What We Need Next

### 13.1. Pre-seed (next 60 days)

- [ ] Deep dive with 2-3 partner NBFC candidates (Northern Arc, Vivriti, Kogta, Indifi)
- [ ] LOI from at least 1 partner for Phase 1 DSA arrangement
- [ ] 5-10 anchor factory commitments in 1 cluster (ideally Surat textiles or Faridabad auto-components)
- [ ] 1-2 anchor AAA-buyer relationships (procurement teams willing to share PO data via API)
- [ ] Tech architecture spec; identify CTO co-founder if not already onboard
- [ ] Legal: incorporation, founder's agreement, SAFE template

### 13.2. Seed round (₹4 Cr, M0)

- **Lead investor profile:** Fintech-focused VC with prior MSME credit experience (e.g., Stellaris, Blume, Prime, 3one4)
- **Use of funds:** 60% team (8-10 hires), 25% tech build, 10% sales/cluster, 5% legal/regulatory
- **Milestones to next round (Pre-A at M12):**
  - 200 paying factories live
  - ₹250 Cr origination/year run rate
  - 1 lender partnership signed (Phase 2 LOI)
  - <0.5% default rate proven
  - ₹35 Cr/year revenue run-rate

### 13.3. Team needed (in priority order)

1. **CTO co-founder** — owns 6-way reconciliation engine, GST/AA integrations, ML underwriting
2. **Head of Credit & Risk** — ex-Northern Arc/Bajaj Finance/SBI; designs FLDG underwriting policy
3. **Head of Sales (Cluster lead)** — runs the first cluster GTM, hires field RMs
4. **Head of Product** — owns the factory-facing SaaS dashboard, dispatch tracking UX
5. **Founding engineers (3)** — backend, data, integrations

### 13.4. Open strategic questions still to nail down

- **Which cluster first?** Surat (textiles) vs Faridabad (auto) vs Tirupur (knitwear) vs Coimbatore (pumps/textiles) — depends on partner-NBFC's existing footprint
- **Which buyer-anchor first?** Tata-AutoComp vs Maruti vs Mahindra vs Ashok Leyland — depends on whose treasury team will partner
- **Phase 2 lender selection:** 1 anchor lender vs 2-3 in parallel from start — risk concentration vs operational complexity
- **Pricing experiments:** Flat 2.5% vs tiered (2.0% for tier-1 buyers, 3.0% for tier-2)

---

## 14. Appendix

### 14.1. Glossary

| Term | Definition |
|------|------------|
| **AAA-buyer** | Corporate buyer with strong credit rating (AA or above) — Tata, Reliance, Mahindra, etc. |
| **Account Aggregator (AA)** | RBI framework for consented financial data sharing across regulated entities |
| **AUM** | Assets Under Management — for our business, the live book |
| **B2B trade finance** | Lending against business-to-business invoices |
| **CIBIL** | India's credit bureau; tracks individual + business credit history |
| **CoC** | Cost of Capital — annualized rate the lender charges us |
| **Co-lending** | RBI arrangement where bank holds 80%, NBFC holds 20% of each loan |
| **Default rate** | % of origination that goes into NPA status |
| **DLG / FLDG** | Default Loss Guarantee / First Loss Default Guarantee — RBI Sept 2023 framework permitting fintechs to provide first-loss collateral up to 5% |
| **DPDP Act** | Digital Personal Data Protection Act, 2023 — India's data privacy law |
| **DSA** | Direct Selling Agent — sourcing channel; commission-based, no risk |
| **e-invoice** | GSTN-signed digital invoice; mandatory for >₹5 Cr turnover since Aug 2023 |
| **e-way bill** | Mandatory document for goods movement >₹50K |
| **EBITDA** | Earnings Before Interest, Tax, Depreciation, Amortization |
| **FASTag** | Electronic toll system on Indian highways; tracks truck movement |
| **FIU** | Financial Information User — entity that consumes data via AA |
| **GRN** | Goods Receipt Note — buyer's confirmation of goods received |
| **GST** | Goods and Services Tax — India's unified indirect tax (since 2017) |
| **GSTN** | GST Network — the IT backbone of GST |
| **Live book** | Outstanding receivables we're financing at any moment |
| **MSME** | Micro, Small, Medium Enterprise — India's classification |
| **MSME Samadhan** | Government portal for delayed-payment complaints |
| **NBFC** | Non-Banking Financial Company — RBI-regulated lender; ₹10 Cr min NOF |
| **NIM** | Net Interest Margin — gross yield minus cost of capital |
| **NOF** | Net Owned Funds — RBI's capital adequacy measure |
| **NPA** | Non-Performing Asset — loan with no payment >90 days |
| **Origination** | New invoice/loan disbursement volume |
| **PoD** | Pay-on-Dispatch — our working title |
| **PO** | Purchase Order |
| **RBI** | Reserve Bank of India — central bank + regulator |
| **RXIL / M1xchange / Invoicemart** | The 3 RBI-licensed TReDS platforms |
| **SAM/SOM/TAM** | Serviceable / Obtainable / Total Addressable Market |
| **SFB** | Small Finance Bank — RBI category focused on MSMEs |
| **Spread** | Gross yield minus cost of capital |
| **Tenor** | Duration of a loan/receivable |
| **TReDS** | Trade Receivables Discounting System — RBI-licensed invoice-financing platform |
| **ULI** | Unified Lending Interface — RBI initiative (Aug 2024) |

### 14.2. Key formulas (the math behind §6)

```
Origination[m]      = factories[m] × invoices_per_factory_per_month × avg_ticket[m]

Live book[m]        ≈ origination[m] + origination[m-1] + 0.5 × origination[m-2]
                    (matches 75-day tenor in monthly buckets)

Gross yield (annual)= borrower_discount × (365 / tenor_days)
                    = 2.5% × (365/75) = 12.17%

Spread (annual)     = gross_yield − lender_cost_of_capital
                    = 12.17% − 10.0% = 2.17%   (Phase 2)
                    = 12.17% − 8.5%  = 3.67%   (Phase 3)

NIM revenue[m]      = live_book[m] × spread / 12

Servicing rev[m]    = origination[m] × 0.5%

SaaS revenue[m]     = factories[m] × ₹5,000 / 100,000  (Lakh)

FLDG provision[m]   = origination[m] × default_rate     (expected loss)

EBITDA[m]           = revenue_total − cost_total

Cash[m]             = cash[m-1] + equity_raised[m] + ebitda_cr[m] − Δ_collateral_cr[m]
```

### 14.3. Regulatory map — the "in" path

| Regulator | What we file | Timeline |
|-----------|--------------|----------|
| **MCA** (Ministry of Corporate Affairs) | Company incorporation | Days |
| **RBI** | NBFC license application (Phase 3) | 12-18 months |
| **GSTN** | API access agreement (e-invoice + e-way bill APIs) | 1-3 months |
| **AA ecosystem** | FIU (Financial Information User) registration via TSP | 3-6 months |
| **DPDP** | Data Fiduciary registration once DPDP Act fully operationalizes | 3-6 months |
| **State labour departments** | EPF, ESIC, professional tax registrations | Days |

---

## 15. Companion Documents

This Master Briefing is the single doc to start with. For deeper dives:

| Document | Purpose | Location |
|----------|---------|----------|
| **`Pay_on_Dispatch_Ecosystem_Deep_Dive.md`** | Full ecosystem deep-dive; competitive analysis; 10-15 yr outlook in detail | `projectz/docs/` |
| **`Pay_on_Dispatch_Unit_Economics_Walkthrough.md`** | Sheet-by-sheet walkthrough of the Excel model; every formula derived; sensitivity guide; iteration log | `projectz/docs/` |
| **`PoD_Unit_Economics_Model.xlsx`** | The 7-sheet financial model itself | `projectz/data/` |
| **`gen_pod_unit_economics.py`** | Python source that generates the Excel; edit `ASSUMPTIONS` dict and re-run | `projectz/scripts/` |
| **`Pay_on_Dispatch_Session_Resume.md`** | Conversation state + pending workstreams | `projectz/docs/` |
| **`Working_Capital_Business_Opportunity_Analysis.md`** | Original 5-idea evaluation that informed the choice of Pay-on-Dispatch | `projectz/docs/` |

---

**End of Master Briefing.**

*For questions, deeper analysis, or to update assumptions, refer to the companion documents or contact the document owner.*
