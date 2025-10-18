"""
Block Module

Represents a single block in the blockchain.
Each block contains transactions, timestamps, and links to the previous block.
"""

import hashlib
import json
import time
from typing import List
from transaction import Transaction


class Block:
    """
    A block in the blockchain.
    
    Each block contains:
    - An index (position in the chain)
    - A timestamp (when it was created)
    - A list of transactions
    - The hash of the previous block
    - A nonce (used for mining/Proof of Work)
    - Its own hash
    """
    
    def __init__(self, index: int, transactions: List[Transaction], 
                 previous_hash: str, timestamp=None):
        """
        Initialize a new block.
        
        Args:
            index: The position of this block in the chain
            transactions: List of Transaction objects
            previous_hash: Hash of the previous block in the chain
            timestamp: When the block was created (defaults to current time)
        """
        self.index = index
        self.timestamp = timestamp or time.time()
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = 0  # Used for Proof of Work
        self.hash = self.calculate_hash()
    
    def calculate_hash(self) -> str:
        """
        Calculate the SHA-256 hash of the block.
        
        The hash is calculated from:
        - Block index
        - Timestamp
        - Transaction data
        - Previous block's hash
        - Nonce (for mining)
        
        Returns:
            The hexadecimal hash string
        """
        # Convert transactions to a consistent string format
        transactions_string = json.dumps(
            [tx.to_dict() for tx in self.transactions],
            sort_keys=True
        )
        
        # Create a string with all block data
        block_string = (
            f"{self.index}"
            f"{self.timestamp}"
            f"{transactions_string}"
            f"{self.previous_hash}"
            f"{self.nonce}"
        )
        
        # Hash the string using SHA-256
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty: int):
        """
        Mine the block using Proof of Work.
        
        This function keeps changing the nonce until the hash starts
        with the required number of zeros (determined by difficulty).
        
        Args:
            difficulty: Number of leading zeros required in the hash
        """
        # Create target string of zeros
        target = "0" * difficulty
        
        # Keep trying different nonces until we find a valid hash
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        
        print(f"Block mined: {self.hash}")
    
    def __repr__(self) -> str:
        """String representation of the block."""
        return (
            f"Block #{self.index}\n"
            f"Timestamp: {self.timestamp}\n"
            f"Transactions: {len(self.transactions)}\n"
            f"Previous Hash: {self.previous_hash[:10]}...\n"
            f"Hash: {self.hash[:10]}...\n"
            f"Nonce: {self.nonce}"
        )
