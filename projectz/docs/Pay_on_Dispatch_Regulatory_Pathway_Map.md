# Pay-on-Dispatch — Regulatory Pathway Map

**Working title:** Pay-on-Dispatch (PoD)
**Document type:** Regulatory & licensing strategy companion
**Version:** 1.0 — May 2026
**Owner:** Himanshu Bhatia
**Reading time:** ~30 minutes
**Companion to:** `Pay_on_Dispatch_Master_Briefing.md`

> **Purpose:** Map the full Indian regulatory landscape PoD must navigate, phase by phase, and recommend the sequence that minimises time-to-launch and capital lock-up. This is the document a sophisticated VC partner or top-tier law-firm partner should read to be convinced we understand the regime — including the **2025 regulatory reset** that changed the playing field.
>
> **Disclaimer:** This document synthesises public sources and is intended for strategic decision-making, not as legal opinion. All filings, agreements, and capital structuring should be confirmed with qualified Indian counsel (Cyril Amarchand, Khaitan, Trilegal, Argus Partners, Algo Legal, NDA, etc.) before execution.

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Product Characterization — What PoD Is in Each Phase](#2-product-characterization)
3. [The 2025 Regulatory Reset — What Changed and Why It Matters](#3-the-2025-regulatory-reset)
4. [Phase 1 — LSP + DSA + SaaS (M0–17)](#4-phase-1)
5. [Phase 2 — DLG / FLDG with Partner Lender (M18–47)](#5-phase-2)
6. [Phase 3 — Lending Licence Options Compared (M48+)](#6-phase-3-lending-licence-options)
7. [Cross-Cutting Compliance Layer](#7-cross-cutting-compliance-layer)
8. [Funds-Flow & Collections Architecture](#8-funds-flow--collections-architecture)
9. [Adjacent Optionalities — TReDS, BharatTradeNet, ULI, GIFT-IFSC](#9-adjacent-optionalities)
10. [What We Are *Not* Doing — and Why](#10-what-we-are-not-doing)
11. [Regulatory Risk Matrix](#11-regulatory-risk-matrix)
12. [Recommended Sequence — Decision Gates](#12-recommended-sequence)
13. [Glossary of Regulatory Terms](#13-glossary)
14. [References & Citations](#14-references--citations)

---

## 1. Executive Summary

### 1.1. Our recommended sequence in one page

| Phase | Months | What we **are** in law | Licences we hold | Licences we depend on (partner) | Capital locked |
|-------|--------|------------------------|------------------|----------------------------------|----------------|
| **1 — LSP + SaaS** | M0–17 | Lending Service Provider + DSA + SaaS vendor | None (RBI) | Partner NBFC's CoR | ₹0 |
| **2 — LSP + DLG** | M18–47 | LSP providing 5% Default Loss Guarantee | None (RBI) | Partner NBFC's CoR | DLG collateral on closed monthly cohorts (5% × disbursed cohort, fixed at cohort birth) |
| **3 — NBFC-Factor (acquired) + Co-lending** | M48–54 | Receivables-purchase NBFC; co-lender holding ≥10% per loan | RBI CoR (NBFC-Factor) | Co-lending bank (Architecture I) | ₹10 Cr NOF + 10% balance-sheet retention + acquisition cost |
| **3 fallback** | M50+ | De-novo NBFC-Factor (Plan-B) or NBFC-ICC acquisition + Factor conversion (Plan-C) | RBI CoR | Same | Same as Plan-A + delay cost |

### 1.2. Three regulatory truths that frame everything else

**Truth 1 — The 2025 Reset killed the easy version of the FLDG model.**
On 8 May 2025 the RBI issued the consolidated **Digital Lending Directions, 2025**, replacing the 2022 Digital Lending Guidelines and the 2023 DLG/FLDG Guidelines. The 5% first-loss cap survives as a *guarantee mechanism*, but the **regulated lender can no longer reduce its provisioning** based on our DLG (transition deadline 30 Sept 2025). This shifts the negotiation with partner NBFCs in Phase 2: they bear more capital cost, so they will demand a higher take-rate or tighter underwriting. Phase-2 economics need to be modelled in best/base/stress, not as a single point estimate.

**Truth 2 — Co-lending got dramatically more flexible in 2025.**
The **Co-Lending Arrangements Directions, 2025** (effective 1 Jan 2026) replace the rigid 80:20 PSL-only framework with a **10% minimum retention by each regulated entity**, expanded to **all lending** (not just priority sector). For PoD's Phase 3, this means once we are an NBFC (even a small one), a bank-co-lender can hold up to 90% of each loan with us holding 10% — far less capital-intensive than the old model.

**Truth 3 — The clean Phase-3 path is NBFC-Factor (acquired) + co-lending overlay.**
PoD's economic story is factoring (we pay the factory; we collect from the buyer). The legal form should match. Phase-3 recommendation is to **acquire an existing NBFC-Factor shell** (9–12 months end-to-end, ₹30–80 Cr) and layer **co-lending Architecture I** (PoD 10% + bank 90%) on top within 6 months. Plan-B (de-novo NBFC-Factor) and Plan-C (NBFC-ICC acquisition + later Factor conversion) run as fallbacks. **The product-characterization decision must be made by ~M24** so that target-shortlisting at M30 is on the right licence type.

### 1.3. Critical "watch this" items

| Item | Status (May 2026) | Decision impact |
|------|-------------------|-----------------|
| RBI Digital Lending Directions, 2025 — implementation circulars | Live; LSP register/audit cycle began Nov 2025 | Phase 1 LSP onboarding compliance |
| Co-Lending Directions, 2025 | Effective 1 Jan 2026 | Phase 3 architecture flexibility |
| DPDP Rules, 2025 | Notified 13 Nov 2025; full DF compliance 13 May 2027 | All phases — data architecture |
| BharatTradeNet (BTN) | Phased rollout 2026; export-trade focused | Optionality only; not core to domestic PoD |
| NOF for Base-Layer NBFC | ₹5 Cr (Mar 2025) → ₹10 Cr (Mar 2027) | Phase 3 capital plan |
| Consent Manager registration (DPDP) | Opens 13 Nov 2026 | Not us — but our AA partners may register |

---

## 2. Product Characterization

> **Why this section exists:** Before talking about regulators, we must pin down *what PoD is in law*. The same factual operation — paying a factory at dispatch — can be characterized four different ways, and each invokes a different regulatory regime. A top-tier law firm partner will ask this on minute one.

### 2.1. The four legal characterizations

| Characterization | What it means | Which regulator owns it | What PoD must hold |
|------------------|---------------|--------------------------|---------------------|
| **A. Loan to factory secured by receivable** | Partner NBFC lends to factory; factory's invoice is collateral; factory remains debtor of buyer | RBI (NBFC-ICC) | None directly (we're LSP) |
| **B. Purchase of receivable (factoring)** | Factor (NBFC-Factor or bank) buys the receivable from factory; factor becomes creditor of buyer | RBI (NBFC-Factor) + Factoring Regulation Act, 2011 | None directly (we're LSP) |
| **C. Discounting via TReDS** | Receivable auctioned on TReDS to multiple financiers post buyer-acceptance | RBI (TReDS Master Directions) | None — but we don't compete here today |
| **D. PoD as software-only / DSA / LSP** | We never originate or hold credit; we only sell software and route customers | No RBI licence; flow-down compliance | Contracts with partner RE; LSP obligations |

### 2.2. Where each phase sits

```
Phase 1 (M0–17)    →   D + (A or B) on partner's books
Phase 2 (M18–47)   →   D + (A or B) on partner's books + DLG (5%)
Phase 3 Plan-A     →   B on PoD's books (NBFC-Factor, acquired) + Architecture I co-lending overlay
Phase 3 Plan-B     →   B on PoD's books (NBFC-Factor, de-novo) + Architecture I co-lending overlay
Phase 3 Plan-C     →   A on PoD's books (NBFC-ICC, acquired) → convert to Factor → Architecture I overlay
```

### 2.3. The "loan vs factoring" choice — why it matters

| Dimension | Loan against receivables (NBFC-ICC) | Receivables purchase (NBFC-Factor) |
|-----------|-------------------------------------|-------------------------------------|
| **Legal character** | Debt; factory is borrower; receivable is collateral | True sale; factor is owner of receivable |
| **Documentation** | Loan agreement, hypothecation deed | Master Factoring Agreement, individual assignment notices |
| **Notice to debtor (buyer)** | Not strictly required | Required under FRA, 2011 (debtor must be notified to perfect assignment) |
| **Stamp duty** | Charged on loan agreement (₹100–₹500/state varies) | Charged on assignment deed; stamp implications can be larger |
| **CERSAI filing** | Required for security interest in book debts | Required for assignment of receivables (recommended internal SLA: within 30 days; check current RBI/CERSAI notification for any prevailing statutory window) |
| **Recourse to factory** | Lender always has recourse | Can be **with-recourse** (PoD can claim back from factory) or **without-recourse** (PoD takes full credit risk on buyer) |
| **Buyer credit risk allocation** | Factory still bears it (factory must repay) | With-recourse: factory still bears it. Without-recourse: factor bears it. |
| **TReDS participation** | Not eligible | Eligible (NBFC-Factor can be financier on TReDS) |
| **Principal-business test** | None (general NBFC-ICC has no minimum) | ≥50% assets + ≥50% income from factoring (post 2021 FRA amendment, lowered from 75%) |
| **MSMED Act remedies** | Limited; factory must pursue | **Uncertain — counsel-confirm.** The MSMED Act / Samadhan portal is built around the MSME *supplier*, not obviously an assignee/factor. Treat direct factor-led Samadhan invocation as legally untested, *not* as a bankable enforcement lever. |

### 2.4. Recommended choice (and the wrinkle)

For Phase 3 we propose **NBFC-Factor with a with-recourse master agreement** for the following reasons:

1. **Aligns with our economic story.** "We pay the factory at dispatch and collect from the buyer at maturity" is *factoring*, not *lending*. The legal form should match the substance — clearer for auditors, regulators, and buyers.
2. **TReDS optionality.** As an NBFC-Factor we can plug in as a financier on TReDS without changing licence — useful as a Phase-4 origination channel.
3. **Cleaner enforcement against buyer.** With perfected assignment + buyer notice + payment-direction, we have a direct contractual claim against the buyer rather than a derivative claim through the factory. (Subject to buyer-contract anti-assignment / set-off; see §8.6.)
4. **Statutory remedies under MSMED Act may extend to assignees** in some scenarios. We treat this as *possible upside, not a bankable lever* until counsel-confirmed.

**The wrinkle:** the **principal-business test** (50% assets + 50% income from factoring) is binding. If PoD wants flexibility to also do invoice-discounting-style lending, working-capital lines, or buy-now-pay-later for buyers, those activities must collectively stay under 50%. **Practical implication:** if our roadmap includes meaningful non-factoring lending (e.g., direct working-capital loans to factories, buyer-side BNPL), we should hold a **two-NBFC structure** by Phase 4 — one NBFC-Factor for the dispatch product, one NBFC-ICC for the rest. This is similar to how some fintechs run Bajaj-Finance + Bajaj-Housing as separate licences.

> **Action item for Phase 1:** finalise the Phase-3 characterization decision by **M24** so that any acquisition target we evaluate at M30 has the right shell licence.

---

## 3. The 2025 Regulatory Reset

> Five regulatory developments between January 2025 and December 2025 reshaped the playing field for PoD. This section explains each one and how PoD adapts.

### 3.1. RBI Digital Lending Directions, 2025 (issued 8 May 2025)

**What it is:** A consolidated master direction that **replaces** the September 2022 Digital Lending Guidelines and the June 2023 DLG/FLDG Guidelines.

**What changed (relative to 2022/2023):**

| Element | Old rule | New rule (2025) |
|---------|----------|-----------------|
| **DLG provisioning relief** | Lender could reduce ECL provisions to the extent of fintech DLG cover | **Lender must provision in full**; DLG cover is excluded from ECL math (transition by 30 Sept 2025) |
| **DLG cap** | 5% of underlying portfolio | **Unchanged at 5%** |
| **Guarantee mechanism** | Permitted as cash deposit, FD lien, BG | **Same — still permitted as a guarantee** |
| **LSP regulation** | Light-touch | **Explicit register, annual due-diligence audit, contract minimums, single-account funds flow** |
| **DLA reporting** | Indirect | **DLA must be reported on RBI's CIMS portal by 15 June 2025**; ongoing register maintained by RE |
| **Fund flow** | Some flexibility for fintech-controlled accounts | **Borrower↔lender direct; no LSP-controlled pool/pass-through** |
| **Multi-lender LSP rules** | Not codified | **Codified, enforced 1 Nov 2025** — must show all available offers transparently |
| **Data localisation** | Generally yes | **Explicitly: borrower personal data must reside in India** |

**Why this matters for PoD:**
- Phase 2 economics shift. The provisioning carve-out was the *single biggest reason* a partner NBFC accepted a fintech-FLDG arrangement at attractive economics. With that gone, the partner NBFC's risk-adjusted return on the program drops, and they will rebalance by:
  - charging us a higher origination/servicing fee (best case: +25–50 bps);
  - tightening underwriting and approving fewer factories (base case);
  - or refusing to expand the program past pilot scale (stress case).
- Phase 1 LSP work is now formalised and audited. PoD must be **operationally ready for the LSP register** with policies, SOC2-style controls, and audit cooperation from M0.

### 3.2. RBI Co-Lending Arrangements Directions, 2025 (effective 1 Jan 2026)

**What it is:** Replaces the November 2020 Co-Lending Master Direction.

**What changed:**

| Element | Old (2020) | New (2025) |
|---------|------------|------------|
| **Scope** | Priority Sector Lending only | **All lending** (PSL claim still available where eligible) |
| **Split** | Bank: 80%, NBFC: 20% (rigid) | **Each RE retains ≥10%**; balance by mutual agreement |
| **Eligibility** | Banks (excl SFB/RRB/LAB) + NBFCs (incl HFC) | **Same scope expanded with All-India FIs** |
| **Asset classification** | Independently | **Borrower-level NPA reporting unified** between partners |
| **DLG** | Permitted; counted into provisioning | **Permitted; same 2025 provisioning carve-out applies** |

**Why this matters for PoD:**
- Phase 3c (co-lending with bank) is now the **most capital-efficient** Phase-3 architecture. Once we are an NBFC, we can hold 10% of each loan and let a bank fund 90%. Combined with our existing FLDG architecture this means **PoD takes 10% balance-sheet exposure + 5% DLG = 15% effective skin-in-the-game** for the loan, vs ~100% if we lent solo.
- PSL is still claimable by the bank where the borrower qualifies (most MSME factories ≤ ₹50 Cr turnover and most micro-enterprises do qualify), preserving the bank's incentive to partner.

### 3.3. NBFC NOF — phased increase

| Date | Minimum NOF for Base Layer NBFC |
|------|----------------------------------|
| Until 31 Mar 2025 | ₹2 Cr (legacy) |
| From 1 Apr 2025 | **₹5 Cr** |
| From 1 Apr 2027 | **₹10 Cr** |

**Why this matters for PoD:**
- Phase-3 capital plan must size NOF assumption at **₹10 Cr** (not ₹2 Cr or ₹5 Cr) since PoD's NBFC will go live in 2030 (M48 in our Master Briefing timeline). This is consistent with the existing financial model.
- Acquisition targets must already meet the prevailing minimum at the time of change-of-control approval. Several "shell NBFCs" floating in the market with ₹2 Cr NOF are now non-compliant; due-diligence must verify NOF top-up history.

### 3.4. DPDP Rules, 2025 (notified 13–14 Nov 2025)

**Phased enforcement:**

| Date | What comes into force |
|------|------------------------|
| 13/14 Nov 2025 | Definitions; Data Protection Board of India governance |
| 13 Nov 2026 | Consent Manager registration opens |
| **13 May 2027** | **Full Data Fiduciary obligations** (consent, notice, security safeguards, children's data, cross-border transfer rules, breach notifications) |

**Why this matters for PoD:**
- We have a clear runway to **13 May 2027** to be fully compliant. Phase 1 (M0–17, i.e., May 2026 – Oct 2027) ends *after* the DF deadline, so DF compliance is a **Phase-1 deliverable**, not a Phase-2 one.
- Significant Data Fiduciary (SDF) designation: triggered by volume/sensitivity of data. PoD likely qualifies given GST/PAN/financial-statement processing of MSMEs at scale by Y3. SDF carries extra obligations (DPO appointment, DPIA, independent audit). Plan for SDF designation at Y3.
- **Cross-border transfer:** the DPDP Rules permit transfers except to specifically blacklisted countries (the "negative list" model). For PoD this means most cloud and SaaS vendors are OK, but model-training data flows to a US/EU LLM provider need contractual safeguards.

### 3.5. BharatTradeNet (BTN) — announced Budget 2025–26

**What it is:** A unified digital public infrastructure for *international* trade, integrating Customs / DGFT / GSTN / banks / exporters. Designed to digitise 30+ trade documents, embed financing, and reduce export-credit friction for MSMEs. Phased rollout through 2026.

**Why this matters for PoD:**
- BTN is **export-focused**, not domestic. Our core wedge (MSME factory → AAA Indian buyer) is **not directly served** by BTN.
- BTN is **optionality**, not a dependency. If PoD chooses to extend to **export factoring** in Year 4–5, BTN becomes the primary integration target. Until then, we monitor but don't depend.
- Useful in pitches as proof that the government recognises trade-finance digitisation as strategic — tailwind narrative, not core architecture.

---

## 4. Phase 1

**Window:** M0 – M17
**Legal character:** PoD is an LSP + DSA + SaaS vendor. Partner NBFC is the lender. The borrower (factory) holds a loan from the partner NBFC; PoD never originates credit on its own books.

### 4.1. What we hold (or apply for) directly

| Registration / Licence | Issuer | Why we need it | Timeline | Cost (illustrative) |
|------------------------|--------|----------------|----------|---------------------|
| **Company incorporation** | MCA | Day-zero legal entity | 1–2 weeks | ₹50K – ₹1L |
| **GST registration** | GSTN/State | Business operations + e-invoice access | 7–14 days | <₹10K |
| **PAN / TAN** | IT Department | Tax compliance | Days | <₹5K |
| **Importer Exporter Code (IEC)** | DGFT | *Optional* — only if we touch any cross-border | Days | <₹5K |
| **EPFO + ESIC + PT** | State labour | Employee compliance | 1–4 weeks | Statutory rates |
| **Shops & Establishments / Factory licence** | Local | Office setup | 2–4 weeks | <₹25K |
| **DPDP — Data Fiduciary readiness** | Self-attested | Required by 13 May 2027 | Build through Phase 1 | ₹15–30L (DPO + tooling) |

### 4.2. What we do *not* directly hold

| Item | Why we don't hold it ourselves | What we depend on |
|------|---------------------------------|--------------------|
| **NBFC CoR** | Phase 1 we don't lend on own books | Partner NBFC's CoR |
| **NBFC-Factor CoR** | Same | (later in Phase 3) |
| **TReDS membership** | We don't compete with TReDS today | Not applicable |
| **Account Aggregator FIU** | The FIU role flows from the RBI **Account Aggregator Master Direction**, not the DL Directions. To be an FIU, an entity must itself be a regulated financial-services entity (bank, NBFC, etc.). In Phase 1 PoD is *not yet* eligible; the **partner RE acts as FIU** and PoD plugs into that flow as an LSP/TSP integrator via Sahamati-empanelled AAs. | Partner NBFC as FIU; we use a TSP (Setu / Perfios / Finvu) |
| **NBFC-AA** | Different licence (consent-aggregation only); restrictive — must be the *only* business of the entity. We don't want this. | Sahamati-empanelled AAs (CAMS, OneMoney, NESL-AA, etc.) |
| **PMLA / KYC ownership** | RE retains legal ownership per Master Direction on Outsourcing. PoD performs KYC operationally under contractual flow-down + audit. | Partner NBFC's KYC policy |

### 4.3. LSP obligations under DL Directions, 2025 — what PoD must operationally deliver

These are *RE obligations* with operational responsibility flowed down to PoD via contract and audit:

1. **Single-account funds flow.** All disbursements go from the **lender's account directly to the factory's bank account**. Repayments go from buyer's bank account to the lender's escrow / collection account. **No PoD-controlled pool or pass-through account at any stage.** (See §8 — Funds-Flow Architecture.)
2. **Key Fact Statement (KFS).** Standard RBI-prescribed KFS digital document delivered to factory pre-disbursal: APR, fees, charges, recovery agent details, grievance officer details, etc. PoD's UX must surface this, factory must explicitly acknowledge, and acknowledgement must be auditable.
3. **DLA listing.** Our digital lending app/portal must be on the partner NBFC's RBI-CIMS-reported DLA register. CIMS must be updated when a DLA is **added, ceased, or has reportable particulars change** — not for every minor software release.
4. **LSP register entry.** Partner NBFC maintains a live register of LSPs (us). Our policies, controls, ownership, audit reports flow to the NBFC for annual review.
5. **Grievance redressal.** Toll-free number, email, escalation matrix. Must be displayed to factory, with maximum-30-day resolution clock and clear escalation path to **RBI's Integrated Ombudsman Scheme (RB-IOS)** via the **CMS portal** (cms.rbi.org.in).
6. **Data localisation.** Personal data of factories (and their authorised signatories) must reside in India. Cloud hosting must be Indian region; vendor contracts must permit India-only processing where required.
7. **Recovery practices.** Recovery agents engaged by PoD on behalf of partner NBFC must be in the partner's published list, follow the Fair Practices Code, and not engage in coercive practices.
8. **Cooling-off / look-up period.** Borrowers are entitled to exit a digital loan within a specified cooling period without penalty (other than APR-pro-rated interest); for B2B receivables financing this is operationalised as a within-D+1 cancellation window.

### 4.4. Data-source integrations (commercial, *not* regulatory licences)

These are integration agreements, **not licences**. They are the technical rails for the 6-way reconciliation engine.

| Source | Integration partner | Purpose |
|--------|---------------------|---------|
| **GSTN — e-invoice IRP** | One of: NIC IRP, ClearTax, Cygnet, Masters India, IRIS | Verify invoice IRN signature |
| **GSTN — e-way bill API** | NIC EWB or partner ASP | Verify e-way bill, transporter, route, validity |
| **FASTag / GPS** | IHMCL (NPCI subsidiary) via partner aggregator (Recko, KarbonCard variants), or telecom-grade telematics | Confirm vehicle movement on the declared route |
| **GRN / buyer side** | Direct integration with anchor buyers (Tata, Mahindra, Maruti) — typically via SAP Ariba / Coupa / Oracle | Confirm receipt of goods at buyer dock |
| **Bank statement (factory)** | Account Aggregator via TSP (Perfios, Finvu, Setu) — partner NBFC = FIU | Cash-flow underwriting |
| **GST returns (factory)** | GSTN public APIs + ASP partner | Turnover, payment patterns |

### 4.5. Phase-1 timeline and gate criteria

| Month | Milestone | Gate |
|-------|-----------|------|
| M0 | Incorporate; sign LoI with partner NBFC; engage Indian counsel | — |
| M1–3 | Build MVP; LSP onboarding documentation with partner NBFC; KFS template; recovery SOP | Partner NBFC sign-off on policies |
| M3 | DSA appointment letter from partner NBFC executed; DLA listed in CIMS | Live for sourcing |
| M4–6 | Pilot in cluster #1 with ~10–20 factories; first disbursals on partner's books | Defaults <0.5%, no compliance breach |
| M6 | EBITDA breakeven (per Master Briefing) | — |
| M9–12 | Cluster #2 + #3; ~100–200 factories; raise Pre-A | Live book ~₹100 Cr on partner's book |
| M12 | DPDP baseline-DF readiness (notice, consent flows, security safeguards); appoint internal data-protection lead; first internal DPIA on the underwriting pipeline | DPDP baseline posture; DPO formally appointed *only if* PoD is designated SDF |
| M17 | Phase-1 close; pivot to Phase-2 FLDG architecture | Lender appetite confirmed; collateral structure agreed |

### 4.6. The "DSA appointment" wrinkle — getting the language right

There is no standalone "DSA registration" with the RBI. What exists is a contractual **DSA appointment** by the lender, governed by the lender's outsourcing policy under the **RBI Master Direction on Outsourcing of Financial Services by NBFCs**. The lender bears ultimate responsibility for DSA conduct. Our DSA agreement template should follow the partner NBFC's existing template (most NBFCs have a standard) plus the LSP-specific addenda from the Digital Lending Directions.

---

## 5. Phase 2

**Window:** M18 – M47
**Legal character:** Same as Phase 1 + PoD provides a **Default Loss Guarantee (DLG)** to partner lender(s), capped at 5% of the static portfolio cohort, in eligible collateral form.

### 5.1. DLG mechanics — what the Directions actually permit

| Parameter | Rule (DL Directions, 2025) | PoD design choice |
|-----------|------------------------------|---------------------|
| **Cap** | 5% of total disbursed amount of the loan portfolio (static cohort) | Set at 5% — uses the full headroom |
| **Cohort definition** | Must be a **fixed/static** portfolio — no top-ups; closed at cohort-creation date | Monthly cohorts; each month's originations are a fresh cohort |
| **Eligible collateral** | (a) cash deposit / lien on FD with the lender, (b) bank guarantee in lender's favour, (c) other instruments specified by RBI | Mix: 70% pledged FD, 30% BG (cheaper at scale, slightly more complex) |
| **Invocation timeline** | Lender must invoke DLG within **120 days** of loan turning overdue | Built into our LMS; triggers automatic notification to lender's risk team |
| **Provisioning effect** | **Excluded** from lender's ECL / provisioning (post 30 Sept 2025) | Lender prices accordingly; we model in best/base/stress |
| **Disclosure** | (a) Lender financial-statement disclosure of DLG arrangements; (b) **DLG-providing LSP must publish on its website monthly the number and amount of portfolios** for which DLG has been offered, and outstanding | Build a public-facing monthly disclosure page from M18; templated CSV/JSON export from LMS |

### 5.2. The 2025-shift implication for our economics — three scenarios

The provisioning-carve-out is the single biggest hit to Phase-2 profitability. Modelling discipline:

| Scenario | What partner NBFC does | Effect on PoD spread |
|----------|------------------------|----------------------|
| **Best** | Absorbs the higher provisioning cost; minor pricing adjustment | -25 bps spread compression vs pre-2025 plan |
| **Base** | Demands +50 bps higher origination fee + tighter ICR/DSCR underwriting; approval rate drops 10% | -75 bps spread; -10% volume |
| **Stress** | Pulls back; refuses to scale beyond pilot; we must find another lender | Flat-line book ~₹500 Cr until alternate partner found |

> **Note (vs Master Briefing):** The current financial model assumes a 2.17% net spread in Phase 2. After the 2025 shift the *effective* base-case net spread is likely **1.4–1.7%**. The next iteration of the unit-economics workbook should re-base Phase 2 spread to 1.5% and re-run cash trajectory; expect the M31 cash trough to deepen, requiring a venture-debt facility ~₹100 Cr (vs ₹50–100 in current model). **This is a flag for Workstream 4 / scenario re-modelling.**

### 5.3. Multi-lender architecture — design choice

Two viable architectures:

**Option I — Single anchor lender (concentrated)**
- Lock in 1 partner (e.g., Northern Arc) for first 18 months of Phase 2
- Pros: deep relationship, simpler ops, single integration
- Cons: concentration risk; if they pull program, ₹500 Cr book stranded

**Option II — Two parallel lenders from M18 (diversified)**
- Run 50/50 or 60/40 with two NBFCs (e.g., Northern Arc + Vivriti)
- Pros: optionality, negotiating leverage, no single point of failure
- Cons: 2× operational complexity, slower learning curve, smaller share of each lender's risk-budget

> **Recommendation:** Option I for M18–M24 (concentration), **transition to Option II by M30** (when the second lender's appetite is clear). Add a **third lender** by M40 ahead of Series C.

### 5.4. Bank vs NBFC partner — which is better?

| Dimension | NBFC partner (e.g., Northern Arc) | Bank partner (e.g., HDFC, Axis) |
|-----------|-----------------------------------|----------------------------------|
| **Speed of partnership** | 6–9 months | 12–18 months |
| **Cost of capital** | 10–11% | 8.5–9.5% |
| **Ticket size flexibility** | High (₹5 L – ₹5 Cr) | Lower flexibility |
| **DLG appetite** | Actively explore | Strict; large banks often refuse DLG entirely post-2025 |
| **Underwriting speed** | 24–48 hrs | 48–96 hrs |
| **Recovery muscle** | Limited | Strong |
| **PSL claim** | Limited | Strong (bank values PSL exposure) |
| **Reputation halo** | Modest | Significant |

> **Recommendation:** **NBFC partner first** (Phase-2 launch); **bank partner from M36** (towards Phase-3 co-lending). The bank partner conversation should begin at M24 because the lead time is 12+ months.

### 5.5. The "static portfolio" structuring constraint

The DLG framework permits guarantee only on a **static, closed cohort**. That is a problem for our model where we are continuously originating. The structuring solution we plan:

- Each calendar **month = one cohort** of disbursals
- All disbursals in that month form the closed static portfolio for DLG purposes; no top-ups added later
- **DLG cap is fixed at cohort birth on the *total disbursed amount* of that cohort** (not on outstanding) — the headroom does **not reinstate** as the cohort amortises or as recoveries come in
- Given a 75-day product, **~3 cohorts are in flight at any time** (current month + two trailing); each cohort closes when it is fully repaid, written-off, or DLG-invoked
- Collateral pledged at cohort birth = 5% × disbursed cohort amount; collateral is released only when the cohort is fully closed

> **Treasury implication (correction vs prior modelling):** Because cap is on disbursed not outstanding, and headroom does not reinstate, the *peak* collateral lock-up at any time ≈ 5% × (3 months of origination), and cumulative collateral grows with cohort flow — not with live book. This is **higher** than a naïve "5% of live book" calculation suggests. The unit-economics workbook needs the corrected accumulation curve.

This requires custom systems on both sides; sized into our tech roadmap and lender's LMS configuration. **Plan ~3 months of joint engineering with partner NBFC at Phase-2 launch.**

### 5.6. Phase-2 LSP compliance checklist (post 2025 DL Directions)

| Requirement | Frequency | Owner |
|-------------|-----------|-------|
| Public website disclosure of DLG portfolios (number + ₹) | Monthly | PoD (LSP) |
| LSP register update with partner RE (controls, audit, KMP changes) | On-change + annual | PoD |
| DLA particulars in CIMS (additions / cessations / material changes) | On-change | Partner NBFC (PoD provides input) |
| Annual due-diligence review | Annual | Partner NBFC |
| Independent audit (BCP, security, data-localisation) | Annual | PoD with empanelled auditor |
| Cohort closure attestation (DLG completed) | Per cohort | PoD + Partner NBFC |
| Grievance MIS to Banking Ombudsman / CMS | Quarterly | Partner NBFC (PoD feeds data) |

---

## 6. Phase 3 — Lending Licence Options

**Window:** M48+
**Legal character:** PoD becomes a regulated lender on its own balance sheet.

This phase has four sub-options. Each has different time, capital, and control profiles.

### 6.1. The four options

| Option | What we hold | Time-to-launch | Capital lock | Control |
|--------|--------------|----------------|--------------|---------|
| **A. De-novo NBFC-ICC** | RBI CoR (NBFC, Investment & Credit Company, Base Layer) | **18–24 months** from filing | ₹10 Cr NOF + book funding | Full |
| **B. NBFC-ICC acquisition** | Same CoR via change-of-control | **9–12 months** from term sheet | ₹15–35 Cr buy + ₹10 Cr NOF top-up + book funding | Full |
| **C. De-novo NBFC-Factor** | RBI CoR (NBFC-Factor, FRA-licensed) | **18–24 months** from filing | ₹10 Cr NOF + book funding | Full |
| **D. Co-lending** (post A/B/C) | A/B/C + co-lending agreement with bank under 2025 Directions | +3–6 months after A/B/C | 10% retention only | Shared |

> **Note on timeline realism:** A de-novo NBFC application has historically taken 12–18 months *from a complete filing*; with KMP fitness checks, IT readiness, and cosmos/PRAVAAH clearances, **18–24 months end-to-end is realistic**. Anyone telling a VC "we'll have an NBFC licence in 12 months from a cold start" is selling optimism. Acquisition is materially faster but introduces transition risk.

### 6.2. De-novo NBFC application — what RBI looks at

| Pillar | What RBI evaluates |
|--------|---------------------|
| **Capital** | NOF ≥ ₹10 Cr (post Mar 2027); evidence of source of funds; clean audit |
| **Promoter & directors fitness** | "Fit and proper" criteria; CIBIL clean; no regulatory adverse history; minimum directors with NBFC/banking experience |
| **Business plan** | 5-year projections; lending policy; risk policy; ALM policy; KYC/AML policy; recovery policy; IT policy |
| **IT readiness** | Core lending system; data-localisation compliance; cybersecurity controls; CIMS reporting capability |
| **Compliance posture** | DPDP, PMLA, Digital Lending Directions, Fair Practices Code |
| **Sectoral policy** | RBI may pause new licences in a sector; monitor RBI Speeches & Bulletins |

**Process flow:**
1. Pre-application discussion with RBI / professional consultants (2–4 weeks)
2. File on PRAVAAH portal with full documentation
3. RBI on-site / off-site review (3–6 months)
4. In-principle approval
5. IT and infrastructure build-out (3–6 months)
6. Final inspection
7. Certificate of Registration (CoR) granted
8. ~30-day operationalisation window

### 6.3. NBFC acquisition — the faster path

**Mechanics (common to ICC and Factor shells):**
- Identify an inactive / dormant target with clean compliance history
- Negotiate term sheet; minimum due-diligence on prior compliance, NPAs, regulatory adverse history, related-party transactions, tax disputes, KYC/AML lapses
- File **change-of-control application** with RBI under the NBFC change-of-management / change-of-control framework
- RBI approval timeline: **9–12 months end-to-end** is realistic (with prior approval + post-closing reporting)
- Post-approval: rebrand, integrate, top up NOF, redirect operations

**ICC-shell vs Factor-shell acquisition — side-by-side**

| Dimension | NBFC-ICC shell | NBFC-Factor shell |
|-----------|----------------|---------------------|
| **Availability** | High — many dormant ICC shells in the market | Low — NBFC-Factor population is small (~10 actively registered with RBI as of 2024) |
| **Acquisition cost** | ₹15–80 Cr (range below) | ₹30–80 Cr typical (scarcity premium) |
| **Time to close** | 9–12 months | 9–12 months (similar process, RBI familiarity slightly different) |
| **Strategic fit (factoring product)** | Need fresh CoR application or sub-entity to pivot to factoring (adds 12+ months) | Immediate fit; principal-business test must be honoured from day-one |
| **Optionality** | Can do factoring + non-factoring lending freely; later get a Factor licence if needed | Must keep ≥50% factoring; non-factoring activities limited unless dual-licence built |

**Realistic acquisition cost (May 2026 market):**

| NBFC profile | Approximate price |
|--------------|---------------------|
| Dormant ICC, clean, ₹2–5 Cr NOF | ₹15–25 Cr (plus NOF top-up to ₹10 Cr by Mar 2027) |
| Active ICC, ₹5–10 Cr NOF, small book | ₹25–40 Cr |
| Active ICC, ₹10+ Cr NOF, ₹50–100 Cr book | ₹40–80 Cr |
| Dormant or small NBFC-Factor | ₹30–50 Cr (scarcity premium) |
| Active NBFC-Factor with operational track record | ₹60–100 Cr |

**Key risks:** (a) hidden compliance failures uncovered post-acquisition, (b) RBI adverse history attaching to the entity, (c) related-party transactions of selling promoter, (d) IT/infrastructure obsolescence requiring rebuild, (e) for Factor-shell: prior-period factoring exposures with disputed buyers.

### 6.4. NBFC-Factor — the alternative

**When this makes sense:**
- We commit to factoring as the *primary* product (matches our economic story)
- We want TReDS access as a Phase-4 origination channel
- We want clean perfected assignment + buyer notice mechanics

**Pure NBFC-Factor or hybrid?**
The 50%-asset / 50%-income principal-business test is binding. **Implication:** if PoD also lends to factories on a non-factoring basis (e.g., direct working-capital line), those activities must stay <50%. To preserve flexibility, we plan a **dual-licence structure** by M60–72:

```
PoD Holdings Ltd
   ├── PoD Factor Pvt Ltd (NBFC-Factor)
   │       — dispatch financing as factoring; TReDS member
   └── PoD Credit Pvt Ltd (NBFC-ICC, optional)
           — buyer-side BNPL; non-factoring working-capital lines
```

Single-licence is acceptable for Phase 3 (M48–60); dual licence becomes worth the overhead from M60+.

### 6.5. Co-lending under 2025 Directions — the leverage layer

Once we are an NBFC (any flavour), co-lending becomes strictly additive — but two distinct architectures must be analysed separately:

**Architecture I — Plain co-lending (no DLG overlay)**

- Loan size: ₹100 (illustrative)
- PoD retention: ₹10 (10%, NBFC capital)
- Bank retention: ₹90 (90%, bank capital — claims PSL where eligible)
- **Effective PoD balance-sheet exposure: ₹10 (10%) per ₹100 disbursed**
- This architecture is unambiguous under the 2025 CLA Directions.

**Architecture II — Co-lending + separate DLG overlay (open question)**

- Same as I, plus PoD as LSP layers a 5% DLG on the bank's 90% participation
- *In theory:* PoD's effective skin-in-the-game = ₹10 (own retention) + ₹5 (DLG on bank's portion) = ₹15 / ₹100
- **Open legal/regulatory question:** Whether an entity that is *itself the co-lending RE* on the same loan can simultaneously act as a DLG-providing LSP under the 2025 DL Directions on the *same* portfolio is **not settled**. Capital-deduction treatment for the PoD-NBFC may also be different from a fintech-LSP-only DLG.
- **Plan:** seek written counsel opinion **before** modelling Architecture II as the base case. Model only Architecture I in the unit-economics workbook until counsel-confirmed.

**Operational requirements (both architectures):**
- 2025 CLA Directions supersede the older CLM-1/CLM-2 nomenclature; current rules require a defined origination model, single KFS to borrower with both lenders disclosed, escrow-routed funds flow, and unified borrower-level NPA classification
- Servicing typically by NBFC; recovery shared per agreement
- PSL claim by bank is contingent on borrower meeting RBI's PSL Master Direction definition

**PoD plan:** Pursue Architecture I with one anchor bank from M48 to amplify NBFC capital efficiency. Architecture II is *upside-only* — only deploy if counsel confirms permissibility and the marginal capital saving justifies the structuring complexity. Target large public-sector bank (SBI, Bank of Baroda, Canara) for PSL credit, plus one private bank (HDFC, Axis, ICICI) for speed.

### 6.6. Phase-3 decision matrix

| Criterion | Weight | A: De-novo NBFC-ICC | B: ICC acquisition | C: De-novo NBFC-Factor | **D: NBFC-Factor acquisition** |
|-----------|--------|---------------------|---------------------|--------------------------|-------------------------------|
| Time-to-launch | 25% | 4 / 10 (18–24 m) | 7 / 10 (9–12 m) | 4 / 10 (18–24 m) | **7 / 10 (9–12 m)** |
| Capital efficiency at scale (with co-lending overlay) | 25% | 8 / 10 | 8 / 10 | 8 / 10 | **8 / 10** |
| Strategic fit (factoring story) | 20% | 4 / 10 | 4 / 10 | 9 / 10 | **9 / 10** |
| Execution risk | 20% | 7 / 10 (process risk) | 5 / 10 (target due-diligence risk) | 7 / 10 | **4 / 10 (scarcity + premium DD)** |
| TReDS optionality | 10% | 0 / 10 | 0 / 10 | 10 / 10 | **10 / 10** |
| **Weighted score** | | **5.0** | **6.0** | **6.7** | **7.7** |

> **Strategic answer (revised, single executable path):**
> **Primary: D — acquire an NBFC-Factor shell.** Best blend of speed (9–12 months) and strategic fit (factoring as legal form day-one). Plan to layer a co-lending overlay (Architecture I) within 6 months of close, giving us 10% balance-sheet exposure per loan with a bank holding 90%.
>
> **Plan-B (parallel from M24): C — file de-novo NBFC-Factor application** as a fallback if (i) we cannot find a clean Factor shell at acceptable price, or (ii) RBI delays the change-of-control approval. The application sits in queue and only activates if Plan-A stalls. Budget: counsel + filing ₹50 L over 18 months.
>
> **Plan-C (Plan-A drops out late): B — acquire NBFC-ICC** and immediately initiate fresh NBFC-Factor CoR application from inside the acquired entity. Adds ~12 months but preserves strategic fit longer-term.
>
> All three paths converge on co-lending overlay (Architecture I) once licensed — that is the capital-efficiency layer, not a separate licence.

---

## 7. Cross-Cutting Compliance Layer

These obligations span all three phases.

### 7.1. DPDP (Digital Personal Data Protection)

DPDP creates two compliance tiers — **baseline Data Fiduciary (DF)** obligations that apply to PoD from day one, and **Significant Data Fiduciary (SDF)** obligations that apply only if the Central Government designates PoD as an SDF (which is *Government's* call, not a self-determination).

**Baseline DF obligations (apply to PoD throughout)**

| Obligation | Phase-1 readiness | Phase-2 enhancement | Phase-3 |
|------------|--------------------|----------------------|---------|
| Notice & consent flows | Build in M0–9 | Operational | Continuous |
| Purpose limitation, accuracy, retention limits | Build in M0–9 | Operational | Continuous |
| Reasonable security safeguards | M0–9 (SOC2-Type II target) | Operational | Operational |
| Breach notification (Data Protection Board) | Workflow ready by M12 | Operational | Operational |
| Data principal rights (access / correction / erasure / grievance) | Workflow + UX by M9 | Operational | Operational |
| Records of processing | M0 | Updated continuously | Updated continuously |
| **Internal data-protection lead** (not a statutory DPO unless SDF) | Appoint by M9 | Continued | Continued |

**SDF-only obligations (apply only on Government designation)**

| Obligation | Trigger | What changes |
|------------|---------|---------------|
| Statutory DPO (resident in India, board-reporting) | SDF designation | Formal appointment with regulator-mandated profile |
| Independent Data Auditor (annual) | SDF designation | Annual third-party audit |
| Mandatory DPIA on each large-scale processing | SDF designation | DPIA upgraded from internal best-practice to statutory artifact |
| Restricted cross-border processing (Government-specified) | SDF designation | May require additional contractual / technical safeguards |

**Cross-border note (independent of DPDP):** RBI's Digital Lending Directions and the Storage of Payment System Data circular separately mandate **Indian data residency for borrower personal data** in the lending context. This is a stricter constraint than DPDP's negative-list model and is the binding rule for our Phase-1/2 architecture.

**SDF likelihood for PoD:** plausible by Y3 given volume + sensitivity of MSME financial data, but *not assured*. We design baseline-DF compliance from M0 and stand ready to upgrade if designated.

### 7.2. KYC / AML / PMLA — who owns it

The RE owns it. PoD operates under outsourcing controls.

| Element | Legal owner | Operational owner |
|---------|-------------|-------------------|
| **CDD (Customer Due Diligence)** at onboarding | Partner NBFC | PoD (collects, RE approves) |
| **CKYC registry filing** | Partner NBFC | PoD facilitates |
| **UBO identification** | Partner NBFC | PoD's onboarding workflow |
| **Sanctions screening** | Partner NBFC | PoD via vendor (Refinitiv / Dow Jones / LexisNexis) |
| **STR / CTR filing to FIU-IND** | Partner NBFC | n/a |
| **Annual KYC review** | Partner NBFC | PoD prompts re-collection |
| **Recordkeeping (10 years post relationship)** | Partner NBFC + PoD | Both |

### 7.3. Fair Practices Code (FPC)

RBI's FPC (Master Direction) applies to all NBFCs and is flowed-down to LSPs. Key behaviours:
- No coercive recovery practices
- Privacy-respecting collection calls (defined hours, no harassment)
- Loan documentation in vernacular if requested
- Penalty disclosure transparent
- Grievance channels visible

PoD's collection / customer-success scripts and SOPs must be FPC-compliant from M0.

### 7.4. RBI Outsourcing Master Direction

Key principle: **the RE may outsource activity, but cannot outsource regulatory responsibility**.

PoD's contract with the partner NBFC must reflect:
- Right of audit (NBFC + RBI inspectors)
- BCP/DR continuity obligations
- Confidentiality, IPR, and data flow definitions
- Sub-outsourcing constraints (we can't sub-out without RE's written consent)
- Termination and exit data-handling

### 7.5. CERSAI filings (relevant from Phase 3)

Once we are an NBFC creating security interests over book debts (Phase 3) or making factoring assignments, **CERSAI registration is critical for enforcement and priority**. Practical regime:

- CERSAI portal onboarding (~1 month)
- Per-transaction filing (₹100–₹500 per filing)
- The exact statutory window for filing has shifted across the SARFAESI / FRA notifications over time. **Treat 30 days post creation as our operational SLA** to preserve enforceability/priority across regimes; verify the prevailing statutory window with counsel at the time of NBFC go-live.
- Failure to register weakens / loses priority and may make enforcement against the security interest contestable.

**Operational implication:** Phase-3 ledger and loan-management system must auto-trigger CERSAI filing API on each disbursement / assignment. Build the integration in Phase 2 (M30+) so it is battle-tested before NBFC go-live.

---

## 8. Funds-Flow & Collections Architecture

> This section codifies the most-overlooked compliance trap: **whose bank account does money touch, and when?**

### 8.1. The hard rule (DL Directions, 2025)

**Borrower repayment must flow directly to the regulated lender's account.** No fintech-controlled pool, no LSP-named escrow that the LSP can sweep, no pass-through through a fintech-owned bank account that aggregates collections before remitting.

### 8.2. PoD's compliant flow (Phases 1 & 2)

**Disbursement:**
```
Lender's Disbursement Account → Factory's Bank Account
                              (direct NEFT/RTGS, no PoD intermediary)
```

**Repayment (Buyer pays at Day 75):**
```
Buyer's Bank → Lender's Designated Collection Account (named to partner NBFC, NOT PoD)
              ↓
              (Lender's reconciliation, NPA classification, etc.)
              ↓
              Lender remits servicing fee + spread share to PoD operating account
```

**PoD's operating account flows:**
- Servicing fees (via lender)
- SaaS subscription fees from factories (separate billing engine, not loan repayment)
- DSA / origination commissions
- Vendor & operating expense payments
- Equity raises
- **Never:** loan-disbursement money, loan-repayment money, DLG-invocation funds

### 8.3. The escrow/TRA structuring choice

For buyer collections, two compliant structures:

**Option I — Lender-owned collection account (preferred)**
- Bank account opened in partner NBFC's name
- Buyers remit into this account against lender-issued mandate
- PoD has read-only API access for reconciliation
- Lender reconciles, applies, retains spread, settles

**Option II — Trust & Retention Account (TRA)**
- Bank-managed escrow account, lender as primary beneficiary
- More common for syndicated trade-finance; useful when 2+ lenders
- Adds 4–6 weeks of bank-onboarding overhead
- Adds bank-fee (₹1–5 L p.a.)

> **Recommendation:** Option I from Phase 1; consider Option II from Phase 2 when multi-lender architecture goes live.

### 8.4. Collection fees and the optical-trap

When PoD becomes an NBFC (Phase 3), our own NBFC's lender-account becomes the borrower-repayment account — same rules, just we're now the RE. The trap to avoid: **even when we become the RE, our SaaS revenue stream and our loan-repayment stream must be separately accounted, separately banked, separately reported**, otherwise audit confusion and regulatory inquiry follow.

### 8.5. Collections perfection — the legal plumbing

The flow in §8.2 ("buyer pays the lender's collection account directly") is **not self-executing**. In Phase 1/2 the product is structured as a *loan to the factory* secured by the buyer-receivable; the buyer is *not* in privity with the lender. To make buyer-direct payment legally enforceable and operationally robust, we need a layered legal stack:

| Layer | What it does | When perfected |
|-------|--------------|----------------|
| **Loan agreement (factory ↔ lender)** | Establishes debt; sets repayment terms | At disbursal |
| **Hypothecation deed over book debts (factory ↔ lender)** | Creates security interest in factory's receivables | At disbursal; CERSAI-filed |
| **Power of Attorney from factory to lender** | Authorises lender to receive buyer payments and apply against the loan | At disbursal; signed PoA |
| **Notice & payment direction to buyer** | Instructs buyer to pay lender's collection account; enclosing assignment of receivable for the specific invoice | At dispatch / invoice issuance |
| **Buyer acknowledgement** *(ideal but not always available)* | Buyer confirms receipt of notice and agrees to pay as directed; defeats anti-set-off claims | Best obtained for top buyers; mandatory for tier-1 anchors |
| **Tripartite agreement (factory + buyer + PoD/lender)** *(optional)* | Most robust; binds buyer contractually to the payment direction | Useful for AAA-buyer programs; relationship-cost high |

**Operational readiness (build by M6):**
- Standardised PoA template approved by counsel
- Buyer-notice template (per buyer or sectoral variant)
- Buyer-acknowledgement workflow with anchor buyers
- Tripartite template held in reserve for top-15 buyers

**Phase-3 (factoring) variant:** The plumbing simplifies legally because the factor *owns* the receivable, but the operational ask of the buyer (notice, acknowledgement, payment direction) is the same. Buyer-acknowledgement becomes more important to perfect the assignment under the FRA, not less.

### 8.6. Buyer-contract diligence — the silent kill-switches

Most large-corporate buyer-supplier contracts contain clauses that can defeat or impair receivable financing. Phase-1 and Phase-2 anchor-buyer onboarding *must* include a contract-clause diligence on each anchor; Phase-3 NBFC-Factor must do this with even more rigour.

| Risk clause | What it does | Mitigation |
|-------------|--------------|------------|
| **Anti-assignment / no-assignment without consent** | Bars factory from assigning the receivable; renders factoring/hypothecation invalid against the buyer | Seek buyer waiver / acknowledgement; under FRA the override is partial — counsel must confirm enforceability for each contract type |
| **Set-off rights (buyer counterclaims, debit notes, cross-PO offsets)** | Buyer can deduct from payment for unrelated disputes — directly hits our recovery | Cap allowed set-off categories in the buyer-notice; require fresh PO for each program |
| **Quality / rejection / return rights** | Buyer rejects goods post-receipt and refuses payment | Tie our 80%/20% disbursal mechanics to GRN; carve-out reserve in pricing |
| **Chargebacks for warranty / servicing / penalties** | Buyer applies historical penalty to current invoice | Time-fence penalties to invoice date; require buyer attestation on a per-invoice basis |
| **Currency / pricing renegotiation clauses** | Buyer reduces invoice value retroactively | Lock invoice value at IRN issuance; treat downward renegotiation as default event |
| **Force-majeure / frustration clauses** | Buyer invokes FM to delay or refuse payment | Standard credit-event handling; insurance overlay (Y3+) |

**Phase-1 buyer-onboarding gate:** No anchor-buyer programme launches without (a) reviewed master purchase agreement, (b) acknowledged buyer-notice template, (c) categorised set-off / chargeback profile, (d) named buyer-side commercial contact.

---

## 9. Adjacent Optionalities

> These are ecosystems we *could* plug into, but don't depend on for the core PoD product.

### 9.1. TReDS — the post-acceptance market

**What it is:** RBI-licensed electronic auction platforms (RXIL, M1xchange, Invoicemart) where buyers' accepted invoices are auctioned to multiple financiers (banks, NBFC-Factors).

**Why we don't compete today:** TReDS finances **only post-acceptance** invoices (Day 30+ in our cycle). PoD's wedge is the **dispatch-to-acceptance gap (Day 0–30)**. TReDS operates on a different time-window.

**Where TReDS becomes useful:**
- **Phase 3 (post-licence):** Once we are an NBFC-Factor, we can join TReDS as a financier and bid on accepted invoices. This gives us a second origination channel for factories already in our system whose buyers are TReDS-onboarded.
- **Buyer onboarding leverage:** TReDS-onboarded buyers signal payment-discipline; useful inputs for our buyer-credit-scoring.

### 9.2. BharatTradeNet (BTN)

**Status (May 2026):** Phased rollout, focused on international trade. Customs / DGFT / GSTN integration in early phases.

**Why it's optional for PoD:** PoD's domestic dispatch wedge does not require BTN. If PoD chooses to add **export factoring** as a Year 4–5 product (selling to export-MSMEs whose buyers are foreign), BTN becomes the integration target.

### 9.3. ULI (Unified Lending Interface)

**Status (May 2026):** Live since Aug 2024; in expansion phase. Standardised APIs for consented data flows in lending.

**Why it matters for PoD:** ULI reduces partner-onboarding cost in Phases 1 and 2. New lender partners can plug into our existing data-pipe via ULI standards rather than bespoke integration. Plan ULI compatibility from M0.

### 9.4. GIFT-IFSC

**What it is:** International Financial Services Centre at Gandhinagar, regulated by IFSCA (separate from RBI). Permits cross-border trade-finance, factoring, banking activities under a different regulatory regime.

**Why it might matter:**
- For **export factoring**, IFSCA's factoring regulations (2024) provide a faster route than RBI for cross-border products
- For **foreign capital structuring** (e.g., USD-denominated debt to fund the book), GIFT-IFSC offers tax and regulatory advantages

**Why we don't pursue today:** Domestic-first focus; complexity-to-value ratio not favourable until Y4+.

### 9.5. MSME Samadhan / MSMED Act

**What it is:** Statutory mechanism for MSMEs to claim 45-day payment + interest from delayed buyers, with adjudication via state Micro-and-Small-Enterprise Facilitation Councils (MSEFCs).

**Why it matters for PoD:**
- **As a customer-feature:** Even in Phase 1, we can offer "Samadhan filing as a service" via the factory itself (₹5–10K/case) — small revenue line but high stickiness; PoD acts as facilitator, factory remains complainant.
- **As a recovery lever for the factor (uncertain):** The MSMED Act's machinery and the Samadhan portal are built around the MSME *supplier* as complainant. Whether an *assignee* (PoD as NBFC-Factor) has direct standing to invoke MSEFC remedies is **legally untested** and depends on contractual structuring + counsel opinion. Treat as a *possible* — not bankable — enforcement lever in our Phase-3 recovery toolkit.

This is **not a licence**, just a statutory remedy.

---

## 10. What We Are *Not* Doing

> Including this short section deliberately — credibility comes as much from what we *exclude* as from what we include.

| Item | Why we don't pursue |
|------|---------------------|
| **NBFC-AA licence** | Restrictive: AA must be the *only* business of the entity. We want lending + SaaS + factoring; an AA charter would block all of them. We use third-party AAs (CAMS-AA, NESL-AA, OneMoney) as ecosystem partners. |
| **Kisan Credit Card (KCC)** | Agriculture-specific; we serve manufacturing |
| **RBI Regulatory Sandbox** | Sandbox is a controlled-experiment environment, not a path to a permanent licence. Our regulatory needs are well-understood and don't require sandbox accommodation. |
| **GST anti-profiteering** | Applies to consumer-price increase pass-through; not relevant to B2B finance |
| **FEMA — broadly** | Applicable narrowly to: foreign capital raises (Series B/C with non-Indian investors — handled via standard FDI route), GIFT-IFSC pursuits (Y4+), export factoring (Y4+). Not applicable to current domestic dispatch product. |
| **SEBI — Alternative Investment Fund (AIF)** | An AIF structure could pool capital to fund the book, but adds complexity vs simpler securitisation route under RBI's Securitisation MD. Park for Y3+ as financing optimisation. |
| **IRDAI (insurance) licence** | Could offer credit insurance on receivables — but better as a partner-insurer (Tata-AIG, ICICI Lombard) bolt-on than a self-licence. |
| **Bharat Trade Net (currently)** | International-trade focused; we are domestic-trade focused |

---

## 11. Regulatory Risk Matrix

| # | Risk | Severity | Probability | Mitigation |
|---|------|----------|-------------|------------|
| 1 | **Further FLDG tightening** (cap reduced 5% → 3%, or DLG made entirely ineligible) | High | Medium | Phase 3 NBFC + co-lending architecture reduces dependency on DLG; multi-lender setup; contingency to operate as pure DSA |
| 2 | **DPDP enforcement bar raised** (e.g., specific consent flows mandated for credit data; SDF designation imposed) | Medium | Medium | Baseline-DF readiness from M9; internal data-protection lead from Phase 1; SDF-upgrade plan on standby |
| 3 | **NBFC sectoral licence freeze** (RBI pauses new CoR) | Medium | Low–Medium | Acquisition (Plan-A) less affected than de-novo (Plan-B); pursue both in parallel from M24 |
| 4 | **Co-lending Directions amendment** (e.g., minimum retention raised from 10% to 20%) | Medium | Low | Re-model capital plan; we already model Phase-3 conservatively |
| 5 | **GST e-invoice / e-way bill API access change** (commercial pricing or scope) | Medium | Low | Multiple ASP partners; API redundancy |
| 6 | **MSMED Act amendments** (e.g., mandated automatic factoring of delayed receivables) | Low | Low | Would help us; track for opportunity |
| 7 | **BTN mandates participation** for trade-finance entities | Low | Low | We can plug in if/when needed |
| 8 | **Provisioning rule for NBFC tightened further** | Medium | Medium | Capital plan accommodates; co-lending reduces own-balance-sheet exposure |
| 9 | **Stamp-duty regime change** on factoring assignments (state-by-state) | Low | Medium | Build state-specific stamp-cost model into pricing; structure transactions in cheaper jurisdictions where legal |
| 10 | **Recovery agent regulation tightened** (e.g., licensing for recovery callers) | Low | Medium | In-house recovery + RBI-empanelled agency partners; strict FPC compliance |
| 11 | **Buyer-contract anti-assignment / set-off clauses** defeat factoring on key anchor receivables | High | Medium–High | Buyer-contract diligence at onboarding (§8.6); seek waivers/acknowledgements from anchor buyers; tripartite agreements for top-15 buyers |
| 12 | **Co-lending+DLG legal/accounting question** (Architecture II in §6.5) yields adverse counsel opinion | Medium | Medium | Plan capital math on Architecture I only; Architecture II is upside-only |

---

## 12. Recommended Sequence

### 12.1. Decision-gate timeline

| Month | Phase | Decision / milestone | Gate criteria |
|-------|-------|----------------------|---------------|
| **M0** | P1 | Incorporate; engage counsel; LoI partner NBFC | Term sheet signed; counsel retained |
| **M1** | P1 | Begin GSTN/EWB ASP integration; draft DSA + LSP agreement | 4–6 vendor quotes; legal redlines exchanged |
| **M3** | P1 | DSA appointment live; DLA listed in CIMS | RBI CIMS confirmation |
| **M4** | P1 | Cluster pilot (10–20 factories) launches | First 5 disbursals on partner book |
| **M9** | P1 | DPDP DPO appointed; first DPIA filed | DPB-I-aligned breach playbook |
| **M12** | P1 | Pre-A close; cluster #2/#3 live; ~₹100 Cr book on partner | Default <0.5%; lender appetite confirmed |
| **M15** | P1→P2 prep | DLG architecture finalised with lender; collateral mechanism agreed | Joint engineering plan signed |
| **M18** | **P2 launch** | DLG go-live; first cohort closes; collateral pledged | First DLG-secured cohort fully disbursed |
| **M24** | P2 | Series A close; ₹1,000 Cr book; **product-characterization decision** (NBFC-ICC vs NBFC-Factor) finalised | Decision documented; counsel's opinion obtained |
| **M24** | P2 | Engage M&A counsel; start de-novo NBFC-Factor application (Plan-B) in parallel | RBI pre-application meeting taken; counsel retained |
| **M30** | P2 | NBFC-Factor / ICC shell target shortlist (5+); first round diligence | Target list with sellers' indicative pricing |
| **M36** | P2 | Term-sheet signed with primary acquisition target (preferring Factor-shell, Plan-A) | Term-sheet executed; exclusive DD period begins |
| **M39** | P2→P3 prep | NBFC change-of-control filing with RBI | Filing accepted; clock starts |
| **M42** | P2 | Bank co-lending partner conversation begins (LoI on Architecture I) | LoI from at least one bank |
| **M48** | **P3 launch (Plan-A)** | Change-of-control approval received; close completes; PoD = NBFC-Factor; first own-book disbursal | RBI close-out letter; NOF top-up done |
| **M50–54** | **P3 launch (slip case)** | Change-of-control approval slips; close completes within this window | Same as M48 |
| **M54** | P3 | Co-lending Architecture I live with anchor bank | First co-lent loan disbursed |
| **M60** | P3 | Evaluate dual-licence architecture (add NBFC-ICC sub-entity) if non-factoring lending exceeds 30% of revenue | Board decision; if yes, file fresh CoR |

### 12.2. Capital lock-up trajectory

| Month | NOF / equity locked in regulated capital | Cumulative equity raised | Rationale |
|-------|------------------------------------------|---------------------------|-----------|
| M0 | ₹0 | ₹4 Cr | Pure SaaS+DSA; no regulated capital |
| M18 | ₹25 Cr (DLG collateral) | ₹29 Cr | 5% of ~₹500 Cr book |
| M24 | ₹50 Cr | ₹89 Cr | DLG growing with book |
| M36 | ₹150 Cr | ₹239 Cr | Pre-Phase-3 collateral |
| M48 | ₹10 Cr (NOF) + ₹250 Cr (DLG) + ~₹50 Cr (acquisition) | ₹389–500 Cr | Phase-3 NBFC live |
| M60 | ₹10 Cr (NOF) + ₹540 Cr (DLG/own-book mix) | ₹589 Cr | Y5 steady-state |

### 12.3. Counsel and consultant retainers

| Role | When to engage | Approximate annual retainer |
|------|----------------|------------------------------|
| **Lead corporate counsel** (Indian top-10) | M0 | ₹15–30 L |
| **Specialist regulatory counsel** (RBI / DPDP) | M0 | ₹10–20 L |
| **Litigation counsel** (recovery, MSMED) | M12 | ₹5–15 L |
| **M&A counsel** (NBFC acquisition specialist) | M30 | Project basis ₹50 L–1 Cr |
| **Compliance consultant** (NBFC operations) | M36 | ₹15–30 L |
| **Independent DPDP DPO firm** | M12 | ₹15–25 L |
| **Cyber-audit (CERT-In empanelled)** | M6 | ₹5–10 L per audit |

---

## 13. Glossary

| Term | Definition |
|------|------------|
| **AA / NBFC-AA** | Account Aggregator — RBI-licensed entity that consents-and-routes financial data between providers and users |
| **AIF** | Alternative Investment Fund — SEBI-regulated pooled investment vehicle |
| **BG** | Bank Guarantee |
| **BTN / BharatTradeNet** | Government's planned unified international trade DPI (Budget 2025) |
| **CERSAI** | Central Registry of Securitisation, Asset Reconstruction, and Security Interest of India |
| **CIMS** | RBI's Centralised Information Management System portal (DLA reporting) |
| **CLM-1 / CLM-2** | Co-Lending Models 1 (simultaneous) and 2 (NBFC originates, bank participates) |
| **CoR** | Certificate of Registration (RBI-issued; required to operate as NBFC) |
| **DLA** | Digital Lending App — any app/website used to deliver digital lending |
| **DLG / FLDG** | (First) Default Loss Guarantee — fintech first-loss collateral mechanism |
| **DPDP** | Digital Personal Data Protection Act, 2023 + Rules, 2025 |
| **DPIA** | Data Protection Impact Assessment |
| **DPO** | Data Protection Officer — DPDP-mandated for SDFs and certain processors |
| **DSA** | Direct Selling Agent — sales partner for a regulated lender |
| **ECL** | Expected Credit Loss — IFRS-9 / Ind-AS 109 provisioning method |
| **FIU** | Financial Information User — entity in AA ecosystem that consumes consented data |
| **FPC** | Fair Practices Code (RBI master direction; flowed-down to LSPs) |
| **FRA** | Factoring Regulation Act, 2011 (amended 2021) |
| **GSTN** | Goods and Services Tax Network — IT backbone of GST |
| **IFSCA** | International Financial Services Centres Authority — regulator for GIFT-IFSC |
| **IRP** | Invoice Registration Portal — for GST e-invoicing |
| **KFS** | Key Fact Statement — RBI-prescribed pre-disbursal disclosure to borrower |
| **LSP** | Lending Service Provider — regulated category under DL Directions, 2025 |
| **MSMED Act** | Micro, Small and Medium Enterprises Development Act, 2006 (Samadhan) |
| **NBFC-ICC** | Non-Banking Financial Company — Investment & Credit Company (most general NBFC type) |
| **NBFC-Factor** | NBFC registered to carry on factoring (FRA-licensed) |
| **NOF** | Net Owned Funds — RBI's capital adequacy measure for NBFCs |
| **PSL** | Priority Sector Lending — RBI-mandated bank lending categories |
| **PRAVAAH** | RBI's online portal for licence and approval applications |
| **RE** | Regulated Entity (banks, NBFCs, HFCs, etc.) |
| **SDF** | Significant Data Fiduciary — DPDP-elevated DF status with extra obligations |
| **SFB** | Small Finance Bank — RBI category focused on small-ticket lending |
| **TRA** | Trust & Retention Account — bank-managed escrow for project / trade finance |
| **TReDS** | Trade Receivables Discounting System — RBI-licensed receivables auction |
| **TSP** | Technical Service Provider (in AA context) — e.g., Setu, Perfios, Finvu |
| **ULI** | Unified Lending Interface — RBI's standardised lending data infrastructure |

---

## 14. References & Citations

The following are the primary public sources behind the regulatory claims in this document. Each numbered claim should be verified against the underlying official text before any filing or contract execution.

| # | Topic | Primary source |
|---|-------|----------------|
| 1 | RBI (Digital Lending) Directions, 2025 — issued 8 May 2025 | RBI website + leading law-firm alerts (Argus Partners, Khaitan, Cyril Amarchand, Kochhar) |
| 2 | DLG provisioning carve-out — transition by 30 Sept 2025 | RBI 2025 amendment circular; Economic Times (16 May 2025) |
| 3 | RBI (Co-Lending Arrangements) Directions, 2025 — effective 1 Jan 2026 | RBI Notification ID 12888; analysis: Vinod Kothari, Lexology |
| 4 | NBFC NOF — phased ₹5 Cr (2025) → ₹10 Cr (2027) | RBI Scale-Based Regulation Master Circular |
| 5 | DPDP Rules, 2025 — notified 13–14 Nov 2025 | MeitY Gazette; Bar & Bench analysis |
| 6 | Bharat Trade Net — Budget 2025–26 announcement | Union Budget 2025–26; PIB; Ministry of Commerce releases |
| 7 | Factoring Regulation (Amendment) Act, 2021 | RBI Notification on FRA amendments; Ministry of Finance |
| 8 | NBFC-Factor — RBI registration and 50/50 principal-business test | RBI Master Direction — NBFC-Factors |
| 9 | RBI Master Direction on Outsourcing of Financial Services by NBFCs | RBI Master Circular |
| 10 | Account Aggregator framework (NBFC-AA + FIU) | RBI Master Direction (NBFC-AA); Sahamati / Setu / Perfios documentation |
| 11 | Fair Practices Code (NBFCs) | RBI Master Direction |
| 12 | CERSAI registration (book debts, factoring assignments) | CERSAI portal, FRA Section 19 |

---

## 15. What's Next

This document is the **regulatory companion** to the Master Briefing. After consuming both, the next logical workstreams are:

1. **Workstream 3 — Dispatch-fraud red-team** (operational resilience layer)
2. **Workstream 4 — Stress-test scenarios** (re-baseline Phase-2 economics post-2025 regulatory shift; use the §5.2 best/base/stress framing)
3. **Counsel engagement** — share §2 (product characterization) and §6 (Phase-3 options) with lead regulatory counsel for opinion before Phase-1 fundraise

> **Single most important outcome of this document:** Phase-2 economic re-modelling. The 2025 provisioning shift means our current 2.17% net spread is likely overstated by 50–70 bps. The Master Briefing's Y3–Y4 cash trajectory may need to deepen its venture-debt bridge from ₹50–100 Cr to ~₹100–150 Cr. This should be the first revision to the unit-economics workbook.

---

**End of Regulatory Pathway Map.**

*For deeper regulatory questions or any specific filing, consult retained counsel; this document is strategic guidance, not legal opinion.*
