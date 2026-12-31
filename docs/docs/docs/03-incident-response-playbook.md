# Web3 Incident Response (IR) & Emergency Circuit-Breaker Playbook

**Document ID:** `ABW-OPSEC-003`
**Classification:** Critical Security Operations Runbook
**Target SLA:** `< 15 Minutes` from Alert Detection to Protocol Pause

---

## 1. Threat Detection & Automated Monitoring

Rapid containment requires real-time on-chain telemetry paired with automated circuit breakers:

* **Mempool & Execution Monitors:** Deploy **Forta Detection Bots**, **OpenZeppelin Defender Sentinels**, and **Hypernative / Hexagate** watchers configured to monitor:
* Abnormal TVL outflows (`> 5%` per block or rolling 10-minute window).
* Unauthorized `OwnershipTransferred`, `Upgraded`, or `RoleGranted` events.
* Flash-loan invariant violations and oracle price deviations (`> 3%`).
* **Automated Pause Triggers:** Pre-authorize a dedicated automated sentinel key with strictly scoped `pause()` permissions (zero fund-movement capability) to execute instant circuit-breaking upon high-confidence exploit signatures.

---

## 2. Four-Phase Incident Containment Protocol

### Phase 1: Triage & Containment (`T + 0` to `T + 15 Minutes`)
1. **Trigger Emergency Pause:**
* Activate the `Security-Guardian-Safe` (2-of-5) to execute `pause()` across affected core contracts immediately.
2. **Establish Encrypted War Room:**
* Convene core security engineers, protocol leads, and external incident responders on a pre-configured **Signal** / **Element (Matrix)** channel with disappearing messages disabled for audit preservation.
* **Strict Rule:** Do not discuss exploit mechanics or unpatched attack vectors in public Discord, Telegram, or Slack channels.

### Phase 2: Root-Cause Forensics (`T + 15` to `T + 60 Minutes`)
1. **Transaction Trace Analysis:**
* Inspect attacker transactions using **Phalcon Explorer**, **Tenderly Debugger**, and **Foundry `cast run`** to reconstruct the exact call stack and state mutations.
2. **Blast Radius Assessment:**
* Identify all affected pools, cross-chain bridges, and integrated third-party protocols.
* Verify whether governance keys, frontend DNS/CDN, or CI/CD pipelines were compromised.

### Phase 3: Remediation & White-Hat Negotiation (`T + 1` to `T + 24 Hours`)
1. **Patch Development & Formal Verification:**
* Author the remediation patch, write a regression Foundry PoC reproducing the exact exploit, and verify the fix via **Slither** and **Echidna/Medusa** invariant fuzzing.
2. **On-Chain White-Hat Outreach (If Funds Extracted):**
* Broadcast a verified on-chain message (`UTF-8` input data) from the protocol deployer address offering a structured **10% Safe Harbor White-Hat Bounty** with a clear 24-hour deadline before law enforcement and blockchain forensics escalation.

### Phase 4: Recovery & Post-Mortem (`T + 24 Hours`+)
1. **Staged Unpause & Migration:**
* Execute the audited upgrade through the `Protocol-Root-Safe` timelock, verify storage slot layout integrity, and gradually lift protocol caps.
2. **Public Transparency Post-Mortem:**
* Publish a blameless, technically rigorous post-mortem detailing the root cause, timeline, user fund impact, and permanent architectural safeguards implemented.

---

## 3. Emergency Escalation Contacts & Forensics Partners

| Role / Entity | Responsibility | Verification Channel |
| :--- | :--- | :--- |
| **Incident Commander (AbwenySec)** | War-room lead, exploit triage, patch verification | PGP-Signed Signal / `abwenysec@proton.me` |
| **Security Guardian Signers** | 2-of-5 rapid `pause()` execution | Hardware-authenticated Safe{Wallet} UI |
| **SEAL Emergency Services / White-Hat Coalition** | Emergency war-room support & MEV rescue | Verified SEAL Emergency Services Telegram Bot |
| **CEX Security Desks** | Freezing attacker off-ramp deposits | Direct institutional compliance escalation |
