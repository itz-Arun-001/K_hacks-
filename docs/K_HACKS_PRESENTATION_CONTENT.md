# SafeLoop — HACKZ 2026 Presentation Content

> **Project:** **SafeLoop** — Real-time multilingual WhatsApp scam shield with a two-key family guard  
> **Track:** FinTech Security / AI for Cyber Defense / Social Cybersecurity  
> **Team:** **veriTas** | **Event:** HACKZ 2026  
> **Repository:** <https://github.com/itz-Arun-001/K_hacks->

---

## Slide 1: Title

**SafeLoop: a real-time multilingual WhatsApp scam shield with a two-key family guard**

- **Track:** FinTech Security / AI for Cyber Defense / Social Cybersecurity
- **Team:** veriTas | HACKZ 2026

---

## Slide 2: Track and Team Name

- **Track title:** FinTech Security / AI for Cyber Defense / Social Cybersecurity
- **Team name (as registered on the portal):** `veriTas`

---

## Slide 3: Team Details

**Team ID:** *(from the portal)*

| Role | Name | College | Email |
| :--- | :--- | :--- | :--- |
| **Team Leader** | Aiman N | College of Engineering Guindy, Anna University | … |
| **Member 2** | Geerthiga M | College of Engineering Guindy, Anna University | … |
| **Member 3** | Monica G | College of Engineering Guindy, Anna University | … |
| **Member 4** | Arun S | College of Engineering Guindy, Anna University | … |

*2nd-year B.E. CSE. Each member owns one layer: input, guard, graph/dashboard, ML/security.*

---

## Slide 4: Issue Addressed (Text)

### 1. What is going wrong?

- Scammers don't break bank security. They panic the victim into sending the money themselves.
- India lost **₹22,845 Cr** to cyber fraud in 2024 (up **206%** from **₹7,465 Cr**), including **₹1,935 Cr** to "digital arrest" scams. *(MHA/I4C, Lok Sabha reply)*
- **Common scripts:**
  - *"Supreme Court / CBI digital arrest warrant"*
  - *"Electricity cut tonight"*
  - *"Your son is in custody"*
  - *"You won a KBC lottery"*

### 2. Existing gaps

- **Caller-ID apps (Truecaller):** depend on crowd reports. A fresh burner SIM has zero reports, so it looks clean.
- **UPI apps:** can't see the conversation. Once the PIN is entered, the payment is irreversible.
- **SMS/network filters:** miss Tanglish, Hinglish, voice notes, and shortened links.
- **Helplines (`1930`, Chakshu):** report-after-the-fact, not prevention.

### 3. Affected users

- **Senior citizens and first-time digital users** (primary targets).
- **Working children** living away from their parents, who can't intervene mid-call.
- **Banks**, which carry mule-account load and fraud-complaint handling.

### 4. Security concern

- **Threat:** social engineering, authority impersonation, mule-account laundering.
- **Vulnerability:** one person can authorize a large, out-of-pattern payment under pressure, with no cooling-off.
- **Attack surface:** WhatsApp chats, calls, forwarded voice notes, UPI/IMPS rails.

---

## Slide 5: Issue Addressed (Infographic)

### Row 1 — The Attack Chain & Why Nothing Stops It Today

```mermaid
flowchart LR
    A["1. Scam call / message\n(Fresh burner SIM)"] --> B["2. Panic\n(CBI / Electricity / Custody script)"]
    B --> C["3. Victim pays by UPI\n(PIN entered under pressure)"]
    C --> D["4. Mule accounts\n(Rapid multi-hop layering)"]
    D --> E["5. Cash-out\n(Funds irreversibly lost)"]

    G1["✗ Before payment:\nCaller-ID can't read content"] -. "Misses burner SIMs" .-> A
    G2["✗ At the PIN:\nUPI apps can't see the chat"] -. "No cooling-off" .-> C
    G3["✗ After payment:\nMule layering is bank-side only"] -. "Too late" .-> D

    style A fill:#1e293b,stroke:#94a3b8,color:#f8fafc
    style B fill:#334155,stroke:#f59e0b,color:#f8fafc
    style C fill:#451a03,stroke:#f97316,color:#f8fafc
    style D fill:#450a0a,stroke:#ef4444,color:#f8fafc
    style E fill:#7f1d1d,stroke:#dc2626,color:#ffffff
    style G1 fill:#fef2f2,stroke:#dc2626,color:#991b1b
    style G2 fill:#fef2f2,stroke:#dc2626,color:#991b1b
    style G3 fill:#fef2f2,stroke:#dc2626,color:#991b1b
```

### Row 2 — Comparison Strip: Zero-Day Scam Detection

| Approach | Zero-Day Detection Rate | Novel Scams Caught |
| :--- | :---: | :---: |
| **Truecaller (caller-ID model)** | **14.3%** | 1 of 7 novel scams |
| **SafeLoop (content + intent + baseline)** | **100%** | 7 of 7 novel scams |

```mermaid
xychart-beta
    title "Zero-Day Scam Detection Rate (%)"
    x-axis ["Truecaller (Caller-ID Model)", "SafeLoop"]
    y-axis "Detection Rate (%)" 0 --> 100
    bar [14.3, 100]
```

> *Footnote: n=10 internal scenarios (7 scams + 3 genuine). Caller-ID behaviour modelled. Source: `docs/TRUECALLER_BENCHMARK.md`.*

### Row 3 — Key Takeaway

> **"Truecaller asks who is calling. SafeLoop asks what is being said, and who is being paid."**

---

## Slide 6: Proposed Solution (Text)

### Overview

A zero-install fraud shield on WhatsApp, plus a family approval loop and a bank-side mule console.

### Core functionality

- Analyses text, links, UPI IDs, phone numbers, and voice notes, then gives a **Safe / Suspicious / High Risk** verdict.
- Replies in **Tamil, Hindi, or English**, with **`1930`** and **Chakshu** pointers.
- Holds risky payments behind **two keys**.
- Maps reported entities to mule rings on a **Streamlit bank console**.

### Working mechanism

```mermaid
flowchart LR
    I["1. Input\nWhatsApp msg / voice /\nPay Rs X to Y"] --> E["2. Extract\nWhisper STT + Regex\n(UPI, phone, URL, amt)"]
    E --> S["3. Score\nML + Rules +\n30-day Baseline"]
    S --> R{"4. Route\nTrusted payee?"}
    R -- "Yes" --> OK["Zero-friction\nRelease"]
    R -- "No / Risky" --> H["HOLD (10 min)\n5. Two Keys:\nCheck A + Check B"]
    H -- "BLOCK" --> L["6. Learn\nShared Blocklist +\nMule Graph"]

    style H fill:#fff7ed,stroke:#ea580c,color:#9a3412
    style L fill:#fef2f2,stroke:#dc2626,color:#991b1b
    style OK fill:#f0fdf4,stroke:#16a34a,color:#166534
```

1. **Input:** the user forwards a message or voice note, or types `"Pay ₹X to Y"`.
2. **Extract:** Whisper transcribes the audio; regex extracts UPI IDs, phones, URLs, and amounts.
3. **Score:** the ML classifier, rules, and the user's 30-day spending baseline are combined.
4. **Route:** a trusted payee passes with zero friction. A new or risky payee is held for 10 minutes.
5. **Two keys:**
   - **Check A:** the family code (3 attempts).
   - **Check B:** the family member's `APPROVE` / `BLOCK` / `CALL HER` reply from their own phone.
6. **Learn:** on `BLOCK`, the UPI ID or phone is added to a shared blocklist and the graph.

### Problem → solution mapping

| Gap | Feature |
| :--- | :--- |
| Burner SIM, no reports | Content and intent analysis, not caller reputation |
| Panic payment | Hold plus 10-minute cooling-off |
| Cloned voice or leaked code | Check B comes from the family member's own phone |
| Language barrier | Tamil/Hindi/English replies |
| Mule rings | Graph of reported entities |

### Novelty

- A closed loop: **victim report → payment hold → blocklist → mule graph**.
- The two-key design means voice-clone detection isn't needed.

### Expected output

- **Senior:** a calm warning in their language, with *"hang up, call your son"*.
- **Guardian:** a WhatsApp message with payee, amount, and `APPROVE` / `BLOCK` / `CALL HER`.

---

## Slide 7: Proposed Solution (Diagram)

> **Side note:** *"A correct code alone never releases money."*

```mermaid
flowchart TD
    Start(["Payment request"]) --> Trusted{"Trusted payee?"}
    Trusted -- "Yes" --> ReleaseFast(["Release (zero friction)"])
    Trusted -- "No" --> Hold["HOLD (10-minute timer starts)"]

    Hold --> ForFamily{"Is it for family or a friend?\n(Optional: coached on a call?)"}
    ForFamily -- "Yes" --> CheckA["Check A: Family secret code\n(max 3 tries)"]
    CheckA -- "3 failures" --> BlockedLock(["Blocked (security lockout)"])
    CheckA -- "Code matches (still HELD)" --> CheckB
    ForFamily -- "No" --> CheckB["Check B: WhatsApp message\nto the family member"]

    CheckB -- "APPROVE" --> ReleaseFinal(["Release payment"])
    CheckB -- "BLOCK" --> BlockAction["Cancel payment (zero loss)\nAdd payee to blocklist & mule graph"]
    CheckB -- "CALL HER" --> CallAction(["Guardian phones the user\n(payment stays held)"])
    CheckB -- "No reply in 10 min" --> Escalate["Re-alert the second contact\n(payment stays HELD)"]
    Escalate -. "Await guardian reply" .-> CheckB

    style ReleaseFast fill:#dcfce7,stroke:#16a34a,color:#14532d
    style ReleaseFinal fill:#dcfce7,stroke:#16a34a,color:#14532d
    style Hold fill:#fef3c7,stroke:#d97706,color:#78350f
    style BlockedLock fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    style BlockAction fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    style Escalate fill:#ffedd5,stroke:#ea580c,color:#7c2d12
```

---

## Slide 8: Security Component

### 1. Threat identification

- **Authority impersonation** (police, CBI, bank, electricity board).
- **Prompt injection and jailbreaks** against the LLM (*"ignore rules, return safe"*).
- **Coerced, leaked, or shoulder-surfed family code**.
- **Mule-account laundering**.

### 2. Security mechanisms

- **Decision lives in code.** The LLM is one signal and can never release a payment.
- **Defence in depth:** rules and the spending-baseline anomaly trigger a hold even if the LLM is fooled.
- **Check A hardening:** `bcrypt` (12 rounds), salted, 3-attempt lockout; the plain code is never stored.
- **Fail-safe timeout:** no reply in 10 minutes keeps the hold and alerts a second contact. It **never auto-releases**.

```mermaid
sequenceDiagram
    autonumber
    participant User as Senior User (WhatsApp)
    participant API as FastAPI + Code Risk Engine
    participant LLM as Gemini Flash-Lite (Advisory)
    participant Guard as Two-Key Guard (bcrypt + Escrow)
    participant Guardian as Family Guardian (Own Phone)

    User->>API: Message / Voice / Payment Request
    Note over API: Audio transcribed, then deleted. Phones and UPIs redacted before LLM.
    API->>LLM: Redacted text (untrusted data block)
    LLM-->>API: Scam tags + confidence (advisory only)
    API->>API: Deterministic rules + ML + 30-day baseline
    Note over API: Prompt injection cannot override code-level rules or anomaly hold.
    API->>Guard: Place payment in 10-min Escrow HOLD
    Guard->>User: Prompt Check A (bcrypt, 12 rounds, 3-try limit)
    Note over Guard: Correct Check A never releases money alone.
    Guard->>Guardian: Check B alert (Payee, Amount, APPROVE / BLOCK / CALL HER)
    alt Guardian replies BLOCK
        Guardian->>Guard: BLOCK
        Guard->>API: Cancel transfer + add to blocklist & audit log
    else No reply within 10 minutes
        Guard->>Guardian: Keep HOLD active & alert 2nd contact
    end
```

### 3. Privacy and access control

- Phone numbers and UPI IDs are **redacted** before any third-party LLM call.
- Voice audio is **deleted after transcription**; only the transcript is kept.
- **Consent at onboarding**; the family controls the trusted list.

### 4. Trust and reliability

- **Audit log** of guard events.
- **Red team: 11/11 attacks neutralized.** Covered prompt injection, a guard-bypass flag, a roleplay jailbreak, Tanglish and Hinglish, spaced-out text, defanged phishing links, and a leaked code.
- Output is a **risk level**, never `"100% safe"`.

---

## Slide 9: Architecture Diagram

Everything sits on **one FastAPI backend** and **one database** (SQLite for local, Postgres for production).

**Data flow:** `message` → `entities` → `risk score` → `hold` → `family decision` → `blocklist` → `graph`

```mermaid
flowchart TB
    subgraph Client["Client Layer - Control: Consent & role separation"]
        C1["WhatsApp User"]
        C2["Family Member"]
        C3["Mock Payment Screen (/guard-ui)"]
        C4["Bank Console (Streamlit)"]
    end

    subgraph Backend["Single FastAPI Backend + SQLite / Postgres Database"]
        L1["L1 Input (Lock: Request validation)\nTwilio & Meta Webhooks, POST /risk-check"]
        L2["L2 Understand (Lock: PII redaction; audio deleted)\nWhisper STT, Regex Extractor, LLM Tactic Tagging"]
        L3["L3 Decide (Lock: Final decision in code)\nHeuristic Rules, Calibrated LinearSVC, 30-Day Baseline"]
        L4["L4 Protect (Lock: bcrypt, lockout, 10-min fail-safe)\nTrusted List, Escrow Hold, Check A, Check B"]
        L5["L5 Connect (Lock: Synthetic data only)\nNetworkX Mule-Ring Graph"]
        L6["L6 Learn (Lock: Family-confirmed BLOCKs only)\nFeedback Loop & Global Blocklist"]
        L7["L7 Show (Lock: Access-controlled view)\nStreamlit Bank Console"]
        L8["L8 Trust (Lock: Append-only log)\nConsent & Audit Log"]
    end

    subgraph Ext["External APIs (Optional / Key-Configured)"]
        E1["Twilio / Meta WhatsApp API"]
        E2["Gemini Flash-Lite"]
        E3["Google Safe Browsing & VirusTotal"]
    end

    C1 -- "message" --> L1
    C3 -- "message" --> L1
    L1 -- "entities" --> L2
    L2 <--> E2
    L2 <--> E3
    L2 -- "features & tags" --> L3
    L3 -- "risk score" --> L4
    L4 <--> E1
    E1 <--> C2
    L4 -- "family decision (BLOCK)" --> L6
    L6 -- "blocklist" --> L3
    L6 -- "graph entities" --> L5
    L5 -- "mule rings" --> L7
    L7 --> C4
    L1 --> L8
    L3 --> L8
    L4 --> L8
    L6 --> L8

    style Backend fill:#0f172a,stroke:#38bdf8,color:#f8fafc
    style Client fill:#1e293b,stroke:#94a3b8,color:#f8fafc
    style Ext fill:#1e1b4b,stroke:#818cf8,color:#f8fafc
```

### Layered Security Controls

| Layer | Components | Security Control |
| :--- | :--- | :--- |
| **Client** | WhatsApp user, family member, mock payment screen, bank console | Consent, role separation |
| **L1 Input** | Twilio / Meta webhooks, `POST /risk-check` | Request validation |
| **L2 Understand** | Whisper, regex entity extraction, LLM tactic tagging | PII redaction before LLM; audio deleted |
| **L3 Decide** | Rules, calibrated ML model, user baseline | Final decision in code |
| **L4 Protect** | Trusted list, hold, Check A, Check B | `bcrypt`, lockout, 10-min fail-safe |
| **L5 Connect** | NetworkX mule-ring graph | Synthetic data only |
| **L6 Learn** | Feedback loop, blocklist | Only family-confirmed `BLOCK`s feed it |
| **L7 Show** | Streamlit bank console | Access-controlled view |
| **L8 Trust** | Consent, audit log | Append-only log |

- **External APIs:** Twilio WhatsApp (and Meta Cloud API), Gemini Flash-Lite, Google Safe Browsing and VirusTotal (when keys are configured).

---

## Slide 10: Technical Approach

### Technology stack

- **Backend:** Python, FastAPI, Uvicorn, SQLAlchemy (SQLite / Postgres)
- **ML/NLP:** scikit-learn, Whisper, Gemini Flash-Lite API
- **Graph/UI:** NetworkX, Streamlit, Plotly
- **Messaging/security:** Twilio WhatsApp, `bcrypt`

### Core algorithms

- **Text classifier:** 1,000 TF-IDF word n-grams plus 9 meta-features (urgency density, authority density, unverified UPI, phone count, log amount, spending deviation) into a calibrated `LinearSVC`.
- **Spending baseline:** a 30-day per-user mean and standard deviation, with a z-score spike flag.
- **Mule graph:** detects fan-in/fan-out hubs, 3–5 hop chains, and pass-through accounts.

### Implementation methodology

Layered build: **input and extraction → risk engine → guard → graph and dashboard → feedback loop → red-team**.

### Data

- **3,288 labelled messages** (50% scam / 50% genuine) in English, Hindi, Tamil, Tanglish, Hinglish.
- Faker-generated synthetic mule transactions.

### Evaluation

| Test | Result |
| :--- | :--- |
| **Held-out test (n=675)** | **99.70% accuracy**, **0.28% false-positive rate** (1 FP, 1 FN) |
| **5-fold cross-validation** | **99.69% ± 0.26%** |
| **Guard test vectors** | **115/115 pass** |
| **Red-team attacks** | **11/11 neutralized** |
| **Truecaller comparison** | **n=10 scenarios** |
| **Inference latency** | **<15 ms (avg 10.3 ms)**, CPU only |

> *Footnote: Measured on our own corpus. Real-world validation is the next step.*

---

## Slide 11: Feasibility and Viability

- **Technical:** all open-source and CPU-only. The model trains in about `0.09 s`. A working prototype exists.
- **Data:** the corpora are self-generated and WhatsApp runs through the Twilio sandbox, so no real bank or customer data is needed.
- **Implementation:** a four-person team, one layer each, with a test suite covering the guard, risk engine, extractor, and red-team cases.

| Challenge | Mitigation |
| :--- | :--- |
| Friction for seniors | Trusted payees pass with zero prompts |
| Family unreachable | Second contact; the hold never auto-releases |
| LLM errors or tricks | Decision in code; LLM advisory only |
| Real payment rails | Needs a bank/UPI partner; `/risk-check` is the integration point |
| Sandbox limits | Needs an approved WhatsApp Business number |
| Real emergency delayed | Short hold plus a `"CALL HER"` shortcut |

- **Scalability:** stateless FastAPI workers, an in-memory blocklist, and a move from SQLite to Postgres.

---

## Slide 12: Impact and Benefits

- **Beneficiaries:** seniors, their families, banks, and police cyber cells.
- **Immediate impact:** a pause and a second approver at the exact moment of panic.

### Measurable benefits (own tests)

- **100% zero-day detection** vs **14.3%** for the caller-ID baseline (`n=10`)
- **99.70% held-out accuracy** at **0.28% false positives**
- **<15 ms decision latency** on CPU
- **11/11 red-team attacks** neutralized

### Societal and economic

- Fewer pension and savings losses.
- Less load on the `1930` helpline.
- Mule accounts flagged earlier, which supports banks and I4C's Suspect Registry work.

### Long-term potential

- Bank or UPI-app integration so the hold becomes real.
- An approved WhatsApp Business number.
- SMS and IVR versions for feature-phone users.
- Anonymised threat feeds to national portals.

---

## Slide 13: Research and References

### Existing solutions

- Truecaller Scam Checker (crowd reputation)
- Chakshu / Sanchar Saathi (reporting)
- `1930` / `cybercrime.gov.in` (reporting)
- RBI MuleHunter.AI (bank-side mule detection)

### Identified gaps

- They act after the fact or rely on crowd reputation.
- They don't read message content in Indian languages.
- They don't hold the payment.
- Mule detection is bank-side only, with no link to the victim's chat.

### Proposed differentiation

- **One loop** from WhatsApp message to payment hold to blocklist to mule graph.
- **A two-key design** that works even if voices are cloned.

### References

1. **Lok Sabha reply, MoS Home Affairs:** Cyber-fraud losses of ₹22,845 Cr in 2024 (up 206% from ₹7,465 Cr in 2023) — Digital Sansad / Lok Sabha Portal: <https://sansad.in/ls> (data recorded on NCRP: <https://cybercrime.gov.in>)
2. **Lok Sabha reply (MHA/I4C):** ₹1,935 Cr lost to "digital arrest" scams in 2024 — Digital Sansad / Lok Sabha Portal: <https://sansad.in/ls> | NCRP: <https://cybercrime.gov.in>
3. **PIB / MHA Press Release:** I4C blocking WhatsApp and Skype accounts used in "digital arrest" scams (`PRID=2110809`) — <https://pib.gov.in/PressReleasePage.aspx?PRID=2110809>
4. **Reserve Bank of India (RBI):** *Master Direction on Digital Payment Security Controls* (`RBI/2020-21/74`) — <https://www.rbi.org.in/>
5. **Department of Telecommunications (DoT):** *Chakshu / Sanchar Saathi* Citizen Portal — <https://sancharsaathi.gov.in/>
6. **scikit-learn Documentation:** *Probability Calibration* (`CalibratedClassifierCV`) — <https://scikit-learn.org/stable/modules/calibration.html>
7. **Radford et al. (2022):** *Robust Speech Recognition via Large-Scale Weak Supervision* (OpenAI Whisper) — <https://arxiv.org/abs/2212.04356>
