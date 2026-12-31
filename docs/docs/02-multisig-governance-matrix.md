# Multi-Sig Governance & Role-Based Access Control (RBAC) Matrix
**Document ID:** `ABW-OPSEC-002`
**Classification:** Institutional Treasury & Protocol Governance Standard
**Scope:** Protocol Admin Keys, Treasury Safe{Wallet} Instances, Timelock Controllers, and Guardian Roles

---

## 1. Principle of Privilege Separation

A single Multi-Sig wallet controlling both daily operational expenses and core protocol upgrades introduces catastrophic blast radius. Institutional Web3 architectures must segregate authority across **three distinct governance tiers**.

---

## 2. Institutional Multi-Sig Tier Architecture

| Tier | Safe{Wallet} Instance | Threshold ($M$-of-$N$) | Timelock Delay | Authorized Scope & Capabilities |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1: Root Protocol Governance** | `Protocol-Root-Safe` | **5-of-8** (62.5%) | **72 Hours** | Proxy upgrades (`UUPS`/`Transparent`), parameter bounds, fee switches, adding/removing Tier 2 modules. |
| **Tier 2: Treasury & Liquidity Ops** | `Treasury-Vault-Safe` | **4-of-7** (57.1%) | **48 Hours** | Capital allocation, yield deployment, grant disbursements, multisig signer rotation. |
| **Tier 3: Emergency Circuit Breaker** | `Security-Guardian-Safe` | **2-of-5** (40.0%) | **0 Hours (Instant)** | **Pause-Only** (`pause()`). Strictly prohibited from moving funds, upgrading contracts, or unpausing. |

---

## 3. Signer Diversity & Hardware Mandate

To eliminate correlated failure modes (e.g., a zero-day vulnerability in a single hardware vendor's firmware), signer configurations must enforce **Heterogeneous Diversity**:

1. **Hardware Vendor Diversity:**
* No more than **40% of signers** on any single Multi-Sig may utilize the same hardware wallet manufacturer (e.g., mix of **Keystone 3 Pro**, **Ledger Nano X/Stax**, **Trezor Safe 3/5**, and **GridPlus Lattice1**).
2. **Geographic & Jurisdictional Distribution:**
* Signers must reside across at least **3 distinct legal jurisdictions** and time zones to prevent simultaneous physical coercion or localized regulatory seizures.
3. **Zero Hot-Wallet Policy:**
* Browser-extension hot wallets (MetaMask, Rabby) are strictly prohibited from holding raw private keys for any Multi-Sig tier; they may only serve as **air-gapped watch-only interfaces** paired via QR or USB with hardware signers.

---

## 4. Granular Permission Scoping (Zodiac Roles Modifier)

For routine operational actions (e.g., harvesting rewards or rebalancing approved whitelisted pools), protocols should deploy the **Zodiac Roles Modifier** attached to the `Treasury-Vault-Safe`:

* **Function Selector Whitelisting:** Restrict operator keys to exact `bytes4` function signatures (e.g., `claimRewards()`, `rebalance()`).
* **Parameter Value Pinning:** Enforce strict destination address checks so funds can never leave protocol-owned contracts.
* **Daily Rate Limits:** Cap maximum volume per 24-hour rolling window.

---

## 5. Mandatory Pre-Signing Verification Protocol

Every signer must independently execute the following checklist before approving any transaction hash on their hardware screen:

1. **Simulation Verification:** Inspect the transaction execution trace on **Tenderly** or **BlockSec Phalcon** to verify state diffs, balance changes, and emitted events.
2. **Domain & SafeTxHash Audit:** Verify the EIP-712 `domainSeparator` (Chain ID + Safe Contract Address) and `safeTxHash` using an independent CLI verification script (`scripts/verify_multisig_payload.py`).
3. **Hardware Screen Cross-Check:** Confirm the `safeTxHash` displayed on the physical hardware wallet screen matches the independently computed hash byte-for-byte. **Blind signing is strictly forbidden.**
