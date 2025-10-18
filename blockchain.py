"""
Blockchain Module

The main blockchain class that manages the chain of blocks,
handles transactions, and validates the chain integrity.
"""

from typing import List
from block import Block
from transaction import Transaction


class Blockchain:
    """
    The blockchain - a chain of blocks linked by cryptographic hashes.
    
    Features:
    - Creates and manages the chain of blocks
    - Handles pending transactions
    - Mines new blocks with Proof of Work
    - Validates chain integrity
    - Awards mining rewards
    """
    
    def __init__(self, difficulty: int = 4, mining_reward: float = 100):
        """
        Initialize a new blockchain.
        
        Args:
            difficulty: Mining difficulty (number of leading zeros required)
            mining_reward: Reward given to miners for mining a block
        """
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.pending_transactions: List[Transaction] = []
        self.mining_reward = mining_reward
        
        # Create the genesis block (first block in the chain)
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """
        Create the first block in the blockchain (genesis block).
        
        The genesis block has no previous hash and no transactions.
        """
        genesis_block = Block(0, [], "0")
        genesis_block.mine_block(self.difficulty)
        self.chain.append(genesis_block)
        print("Genesis block created!")
    
    def get_latest_block(self) -> Block:
        """
        Get the most recent block in the chain.
        
        Returns:
            The last block in the chain
        """
        return self.chain[-1]
    
    def add_transaction(self, sender: str, recipient: str, amount: float):
        """
        Add a new transaction to the pending transactions pool.
        
        Transactions aren't added to the blockchain immediately.
        They wait in a pool until a miner includes them in a new block.
        
        Args:
            sender: Who is sending
            recipient: Who is receiving
            amount: How much to transfer
        """
        transaction = Transaction(sender, recipient, amount)
        self.pending_transactions.append(transaction)
        print(f"Transaction added: {transaction}")
    
    def mine_pending_transactions(self, mining_reward_address: str):
        """
        Mine a new block with all pending transactions.
        
        This function:
        1. Creates a new block with pending transactions
        2. Mines the block (Proof of Work)
        3. Adds the block to the chain
        4. Resets pending transactions
        5. Creates a reward transaction for the miner
        
        Args:
            mining_reward_address: Address to send the mining reward to
        """
        # Create a new block with pending transactions
        block = Block(
            index=len(self.chain),
            transactions=self.pending_transactions,
            previous_hash=self.get_latest_block().hash
        )
        
        # Mine the block
        print(f"\nMining block {block.index}...")
        block.mine_block(self.difficulty)
        
        # Add the block to the chain
        self.chain.append(block)
        print(f"Block {block.index} added to the chain!")
        
        # Reset pending transactions and create reward for miner
        self.pending_transactions = [
            Transaction("System", mining_reward_address, self.mining_reward)
        ]
    
    def is_chain_valid(self) -> bool:
        """
        Validate the entire blockchain.
        
        Checks:
        1. Each block's hash is correctly calculated
        2. Each block's previous_hash matches the previous block's hash
        3. Each block meets the Proof of Work difficulty requirement
        
        Returns:
            True if the chain is valid, False otherwise
        """
        # Start from the second block (skip genesis)
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check if the current block's hash is correct
            if current_block.hash != current_block.calculate_hash():
                print(f"Invalid hash at block {i}")
                return False
            
            # Check if the blocks are properly linked
            if current_block.previous_hash != previous_block.hash:
                print(f"Invalid previous hash at block {i}")
                return False
            
            # Check if the block meets Proof of Work requirements
            if not current_block.hash.startswith("0" * self.difficulty):
                print(f"Block {i} doesn't meet Proof of Work requirements")
                return False
        
        return True
    
    def get_balance(self, address: str) -> float:
        """
        Calculate the balance for a given address.
        
        This sums all transactions where the address is sender or recipient.
        
        Args:
            address: The address to check balance for
            
        Returns:
            The current balance
        """
        balance = 0
        
        # Go through all blocks (skip genesis)
        for block in self.chain[1:]:
            for transaction in block.transactions:
                if transaction.sender == address:
                    balance -= transaction.amount
                if transaction.recipient == address:
                    balance += transaction.amount
        
        # Check pending transactions too
        for transaction in self.pending_transactions:
            if transaction.sender == address:
                balance -= transaction.amount
            if transaction.recipient == address:
                balance += transaction.amount
        
        return balance
    
    def display_chain(self):
        """Display the entire blockchain in a readable format."""
        print("\n" + "="*60)
        print("BLOCKCHAIN")
        print("="*60)
        
        for block in self.chain:
            print(f"\n{block}")
            if block.transactions:
                print("Transactions:")
                for tx in block.transactions:
                    print(f"  - {tx}")
            print("-"*60)
        
        print(f"\nPending Transactions: {len(self.pending_transactions)}")
        for tx in self.pending_transactions:
            print(f"  - {tx}")
        
        print(f"\nChain Valid: {self.is_chain_valid()}")
        print("="*60)
