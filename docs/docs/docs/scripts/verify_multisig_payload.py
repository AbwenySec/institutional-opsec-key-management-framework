#!/usr/bin/env python3
"""
AbwenySec Institutional OpSec Tool: Safe{Wallet} EIP-712 Multi-Sig Payload Verifier
-----------------------------------------------------------------------------------
Independently computes EIP-712 Domain Separator, SafeTx Struct Hash, and final
safeTxHash off-chain so hardware wallet signers can verify transaction hashes
byte-for-byte against their physical device screens (eliminating Blind Signing).
"""

import argparse
import hashlib
import sys
from typing import Tuple

try:
from eth_abi import encode
from eth_utils import keccak, to_checksum_address
except ImportError:
print("[!] Missing dependencies. Install via: pip install eth-abi eth-utils", file=sys.stderr)
sys.exit(1)

# Safe v1.3.0 / v1.4.1 EIP-712 TypeHashes
DOMAIN_SEPARATOR_TYPEHASH = keccak(
text="EIP712Domain(uint256 chainId,address verifyingContract)"
)

SAFE_TX_TYPEHASH = keccak(
text=(
"SafeTx(address to,uint256 value,bytes data,uint8 operation,"
"uint256 safeTxGas,uint256 baseGas,uint256 gasPrice,address gasToken,"
"address refundReceiver,uint256 nonce)"
)
)


def compute_domain_separator(chain_id: int, safe_address: str) -> bytes:
"""Computes the EIP-712 Domain Separator for a Safe{Wallet} contract."""
checksum_safe = to_checksum_address(safe_address)
encoded = encode(
["bytes32", "uint256", "address"],
[DOMAIN_SEPARATOR_TYPEHASH, chain_id, checksum_safe],
)
return keccak(encoded)


def compute_safe_tx_hash(
chain_id: int,
safe_address: str,
to: str,
value: int,
data_hex: str,
operation: int,
safe_tx_gas: int,
base_gas: int,
gas_price: int,
gas_token: str,
refund_receiver: str,
nonce: int,
) -> Tuple[str, str, str]:
"""Computes Domain Separator, SafeTx Struct Hash, and EIP-712 safeTxHash."""
clean_hex = data_hex[2:] if data_hex.startswith("0x") else data_hex
data_bytes = bytes.fromhex(clean_hex) if clean_hex else b""
data_hash = keccak(data_bytes)

struct_encoded = encode(
[
"bytes32",
"address",
"uint256",
"bytes32",
"uint8",
"uint256",
"uint256",
"uint256",
"address",
"address",
"uint256",
],
[
SAFE_TX_TYPEHASH,
to_checksum_address(to),
value,
data_hash,
operation,
safe_tx_gas,
base_gas,
gas_price,
to_checksum_address(gas_token),
to_checksum_address(refund_receiver),
nonce,
],
)
struct_hash = keccak(struct_encoded)
domain_separator = compute_domain_separator(chain_id, safe_address)

# EIP-712 Digest: keccak256("\x19\x01" || domainSeparator || structHash)
eip712_payload = b"\x19\x01" + domain_separator + struct_hash
safe_tx_hash = keccak(eip712_payload)

return (
"0x" + domain_separator.hex(),
"0x" + struct_hash.hex(),
"0x" + safe_tx_hash.hex(),
)


def main() -> None:
parser = argparse.ArgumentParser(
description="Verify Safe{Wallet} EIP-712 safeTxHash off-chain before hardware signing."
)
parser.add_argument("--chain-id", type=int, required=True, help="EVM Chain ID (e.g., 1 for Mainnet)")
parser.add_argument("--safe", required=True, help="Safe{Wallet} proxy contract address")
parser.add_argument("--to", required=True, help="Target contract or recipient address")
parser.add_argument("--value", type=int, default=0, help="ETH value in Wei (default: 0)")
parser.add_argument("--data", default="0x", help="Hex-encoded calldata (default: 0x)")
parser.add_argument(
"--operation",
type=int,
choices=[0, 1],
default=0,
help="0 = CALL, 1 = DELEGATECALL (WARNING: High Risk!)",
)
parser.add_argument("--safe-tx-gas", type=int, default=0, help="SafeTxGas (default: 0)")
parser.add_argument("--base-gas", type=int, default=0, help="BaseGas (default: 0)")
parser.add_argument("--gas-price", type=int, default=0, help="GasPrice (default: 0)")
parser.add_argument(
"--gas-token",
default="0x0000000000000000000000000000000000000000",
help="Gas token address (default: Zero Address)",
)
parser.add_argument(
"--refund-receiver",
default="0x0000000000000000000000000000000000000000",
help="Refund receiver address (default: Zero Address)",
)
parser.add_argument("--nonce", type=int, required=True, help="Safe transaction nonce")

args = parser.parse_args()

domain_sep, struct_hash, safe_tx_hash = compute_safe_tx_hash(
chain_id=args.chain_id,
safe_address=args.safe,
to=args.to,
value=args.value,
data_hex=args.data,
operation=args.operation,
safe_tx_gas=args.safe_tx_gas,
base_gas=args.base_gas,
gas_price=args.gas_price,
gas_token=args.gas_token,
refund_receiver=args.refund_receiver,
nonce=args.nonce,
)

print("\n" + "=" * 72)
print(" ABWENYSEC INSTITUTIONAL OPSEC - EIP-712 SAFE TX VERIFICATION")
print("=" * 72)
print(f" Chain ID : {args.chain_id}")
print(f" Safe Address : {to_checksum_address(args.safe)}")
print(f" Target (To) : {to_checksum_address(args.to)}")
print(f" Value (Wei) : {args.value}")
print(f" Nonce : {args.nonce}")
op_label = "0 (CALL)" if args.operation == 0 else "1 (DELEGATECALL - CRITICAL RISK!)"
print(f" Operation : {op_label}")
if args.operation == 1:
print("\n [!!!] ALERT: DELEGATECALL DETECTED. VERIFY TARGET CONTRACT BYTECODE!")
print("-" * 72)
print(f" Domain Separator : {domain_sep}")
print(f" SafeTx Hash : {struct_hash}")
print(f" EIP-712 Digest : {safe_tx_hash}")
print("=" * 72)
print(" [ACTION] Match 'Domain Separator' & 'SafeTx Hash' on Hardware Screen.")
print("=" * 72 + "\n")


if __name__ == "__main__":
main()
