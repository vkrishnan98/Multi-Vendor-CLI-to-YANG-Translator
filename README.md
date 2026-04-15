# Multi-Vendor-CLI-to-YANG-Translator
# CLI to YANG

Converts legacy network CLI commands into structured YANG-style JSON.

## Supported Commands
- interface
- acl
- router ospf
- hostname
- vlan

## Example

Input:
interface eth1 192.168.10.10 down

Output:
JSON structure

How to Run Tests:
pip install -r requirements.txt
pytest
