# Blockchain Architecture

## Visual Structure

```
┌─────────────────────────────────────────────────────────────────┐
│                        BLOCKCHAIN                                │
└─────────────────────────────────────────────────────────────────┘
                               │
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
┌───────────────┐      ┌───────────────┐      ┌───────────────┐
│  BLOCK #0     │      │  BLOCK #1     │      │  BLOCK #2     │
│  (Genesis)    │◄─────│               │◄─────│               │
├───────────────┤      ├───────────────┤      ├───────────────┤
│ Index: 0      │      │ Index: 1      │      │ Index: 2      │
│ Prev Hash: 0  │      │ Prev Hash: ───┼─────►│ Prev Hash: ───┤
│ Transactions: │      │ Transactions: │      │ Transactions: │
│   []          │      │  - Alice→Bob  │      │  - Bob→Eve    │
│ Nonce: 1234   │      │  - Eve→Alice  │      │  - Eve→Alice  │
│ Hash: 00ab... │      │ Nonce: 5678   │      │ Nonce: 9012   │
└───────────────┘      │ Hash: 00cd... │      │ Hash: 00ef... │
                       └───────────────┘      └───────────────┘
```

## Block Structure

```
┌─────────────────────────────────────────────────────────┐
│                        BLOCK                             │
├─────────────────────────────────────────────────────────┤
│  Index: 1                                                │
│  Timestamp: 2025-10-18 12:00:00                         │
│                                                          │
│  Transactions:                                           │
│    ┌──────────────────────────────────────────┐        │
│    │ Alice → Bob: 50 coins                    │        │
│    │ Bob → Charlie: 25 coins                  │        │
│    └──────────────────────────────────────────┘        │
│                                                          │
│  Previous Hash: 00ab12cd34ef56...                       │
│                                                          │
│  Nonce: 5678 (Proof of Work)                            │
│                                                          │
│  ┌────────────────────────────────────────────┐        │
│  │  SHA-256 Hash                              │        │
│  │  00cd34ef56ab12...                         │        │
│  │  (Must start with "00" for difficulty 2)   │        │
│  └────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────┘
```

## Mining Process (Proof of Work)

```
Start with nonce = 0
    │
    ▼
┌────────────────────────┐
│ Calculate Hash         │
│ (using all block data) │
└────────────────────────┘
    │
    ▼
┌────────────────────────┐      NO      ┌─────────────────┐
│ Hash starts with       │──────────────►│ nonce = nonce+1 │
│ required zeros?        │               └─────────────────┘
└────────────────────────┘                       │
    │ YES                                         │
    ▼                                             │
┌────────────────────────┐                       │
│ Block Mined! ✓         │◄──────────────────────┘
│ Add to Blockchain      │
└────────────────────────┘

Example:
  Difficulty 4 requires hash starting with "0000"
  Try nonce = 0: hash = a1b2c3d4... ✗
  Try nonce = 1: hash = 9f8e7d6c... ✗
  Try nonce = 2: hash = 5b4a3c2d... ✗
  ...
  Try nonce = 1847: hash = 0000ab12... ✓ FOUND!
```

## Transaction Flow

```
1. User creates transaction
   Alice → Bob: 50 coins
          │
          ▼
2. Added to pending pool
   ┌─────────────────────┐
   │ Pending Transactions│
   │ - Alice → Bob: 50   │
   │ - Bob → Eve: 25     │
   └─────────────────────┘
          │
          ▼
3. Miner includes in block
   ┌─────────────────────┐
   │    New Block        │
   │  [Transactions]     │
   └─────────────────────┘
          │
          ▼
4. Miner mines block (Proof of Work)
   Finding valid nonce...
          │
          ▼
5. Block added to chain
   ┌─────────────────────┐
   │   Block #N added    │
   │   to Blockchain     │
   └─────────────────────┘
          │
          ▼
6. Miner receives reward
   System → Miner: 100 coins
```

## Chain Validation

```
For each block in the chain:

1. ✓ Check hash is correct
   block.hash == calculate_hash(block.data)

2. ✓ Check previous_hash links to previous block
   block.previous_hash == previous_block.hash

3. ✓ Check Proof of Work requirement
   block.hash.startsWith("0" × difficulty)

If ANY check fails → Chain is INVALID ✗
If ALL checks pass → Chain is VALID ✓
```

## Why Tampering is Detected

```
Original Chain:
Block 1 → Block 2 → Block 3
hash: 00ab  hash: 00cd  hash: 00ef
             ▲              ▲
             │              │
        prev: 00ab     prev: 00cd

Attempt to tamper with Block 2:
1. Change transaction in Block 2
2. Block 2's hash changes: 00cd → 99zz
3. Block 3's previous_hash still points to 00cd
4. Validation fails! ✗

To succeed, attacker would need to:
- Re-mine Block 2 (find new valid hash)
- Re-mine Block 3 (update previous_hash)
- Re-mine all subsequent blocks
- Do this faster than honest miners
- Requires enormous computational power!
```

## Key Concepts Summary

**Immutability**: Once a block is added, changing it requires re-mining all subsequent blocks.

**Proof of Work**: Makes adding blocks computationally expensive, securing the chain.

**Cryptographic Linking**: Each block contains the hash of the previous block, creating an unbreakable chain.

**Consensus**: In a distributed system, the longest valid chain is accepted as truth.

**Transparency**: All transactions are visible and verifiable by anyone.
