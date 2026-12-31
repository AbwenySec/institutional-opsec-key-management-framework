# Standard Operating Procedure (SOP-01): Air-Gapped Cryptographic Key Ceremony
**Document ID:** `ABW-OPSEC-001`
**Classification:** Institutional Security Standard
**Scope:** Root Signers, Treasury Multi-Sig Owners, and Protocol Emergency Guardians

---

## 1. Objective & Threat Model

This Standard Operating Procedure (SOP) defines the mandatory security controls for generating, verifying, and backing up high-privilege cryptographic keys (ECDSA secp256k1 / Ed25519).

### Mitigated Attack Vectors
* **Supply Chain Compromise:** Pre-seeded or tampered hardware wallets.
* **Remote Exfiltration:** Malware, keyloggers, or memory-scraping implants on networked machines.
* **Electromagnetic / Acoustic Side-Channels:** TEMPEST emanations and shoulder-surfing during mnemonic generation.
* **Single Point of Failure (SPOF):** Loss, theft, or coercion of a single key custodian.

---

## 2. Pre-Ceremony Environment Hardening

Before initiating key generation, the physical and digital environment must satisfy the following baseline:

1. **Faraday & RF Isolation:**
* All mobile devices, smartwatches, wireless peripherals (Bluetooth/Wi-Fi), and IoT devices must be removed from the ceremony room.
* Wi-Fi, Bluetooth, and Ethernet controllers on the host machine must be physically disconnected or disabled at the BIOS/UEFI firmware level.
2. **Ephemeral Air-Gapped OS:**
* Boot from a cryptographically verified (PGP-signed) live ISO of **Tails OS** or **Qubes OS** on a machine with no internal persistent storage (SSD/HDD physically removed).
3. **Hardware Wallet Verification:**
* Verify tamper-evident packaging seals under high-resolution video recording.
* Validate device firmware attestation using a separate online verification terminal prior to air-gapped initialization.

---

## 3. Entropy Generation & Key Derivation Protocol

Relying solely on a single hardware random number generator (TRNG) introduces black-box trust assumptions. Institutional keys must utilize **User-Augmented Entropy**:

1. **256-Bit Physical Entropy:**
* Roll casino-grade dice (minimum 100 rolls) or draw from an audited physical entropy source to generate raw entropy.
* Combine physical entropy with the hardware wallet's internal TRNG via SHA-256 mixing.
2. **BIP-39 / BIP-32 / BIP-44 Derivation:**
* Generate a **24-word BIP-39 mnemonic** (256-bit security).
* Enforce a high-entropy **BIP-39 Passphrase (25th word)** stored separately from the seed words to neutralize physical seed extraction attacks.
* Derive public addresses (`m/44'/60'/0'/0/0`) on the air-gapped device and export **only the Extended Public Key (`xpub`) or Ethereum public address** via QR code.

---

## 4. Cryptographic Backup & Geographically Distributed Custody

Paper backups are strictly prohibited due to fire, water, and degradation risks.

* **Primary Backup Medium:** Marine-grade **316 Stainless Steel** or **Titanium** plates (stamped or engraved, never ink-printed).
* **Threshold Splitting (Optional for Root Keys):**
* Utilize **SLIP-39 (Shamir's Secret Sharing)** configured as a **3-of-5** split across independent trustees.
* Never store more than one shard in the same geographic jurisdiction or legal entity.
* **Tamper-Evident Sealing:**
* Seal each titanium plate inside serialized, tamper-evident security bags.
* Store sealed units inside Class-3 bank safety deposit boxes or institutional vaults across distinct geographic regions.

---

## 5. Post-Ceremony Sanitization & Verification

1. **Test-Sign Verification:**
* Perform a dry-run signature verification on a non-production testnet or zero-value EIP-712 message to confirm the exported public address matches the air-gapped private key.
2. **Memory Zeroization:**
* Power down the air-gapped workstation completely and wait 60 seconds to ensure DRAM cold-boot decay.
* Destroy all scratch paper, thermal prints, or temporary notes via cross-cut shredding and incineration.
3. **Ceremony Attestation Log:**
* Record the ceremony timestamp, participant public keys, hardware serial numbers, and resulting public addresses in an immutable, GPG-signed audit log.
