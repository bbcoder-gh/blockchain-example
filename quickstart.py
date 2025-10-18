"""
Quick Start Guide

Simple examples to get you started with the blockchain.
"""

from blockchain import Blockchain


def example_1_basic_usage():
    """Example 1: Basic blockchain usage."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Blockchain Usage")
    print("="*60)
    
    # Create a blockchain
    blockchain = Blockchain(difficulty=3, mining_reward=50)
    
    # Add transactions
    blockchain.add_transaction("Alice", "Bob", 100)
    blockchain.add_transaction("Bob", "Charlie", 50)
    
    # Mine a block
    blockchain.mine_pending_transactions("Miner1")
    
    # Check balances
    print(f"\nAlice's balance: {blockchain.get_balance('Alice')}")
    print(f"Bob's balance: {blockchain.get_balance('Bob')}")
    print(f"Charlie's balance: {blockchain.get_balance('Charlie')}")
    print(f"Miner1's balance: {blockchain.get_balance('Miner1')}")
    
    # Validate the chain
    print(f"\nIs blockchain valid? {blockchain.is_chain_valid()}")


def example_2_multiple_blocks():
    """Example 2: Creating multiple blocks."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Multiple Blocks")
    print("="*60)
    
    blockchain = Blockchain(difficulty=3)
    
    # Block 1
    blockchain.add_transaction("Alice", "Bob", 50)
    blockchain.mine_pending_transactions("Miner1")
    
    # Block 2
    blockchain.add_transaction("Bob", "Charlie", 25)
    blockchain.add_transaction("Charlie", "Dave", 10)
    blockchain.mine_pending_transactions("Miner2")
    
    # Block 3
    blockchain.add_transaction("Dave", "Alice", 5)
    blockchain.mine_pending_transactions("Miner3")
    
    # Display the chain
    blockchain.display_chain()


def example_3_viewing_blocks():
    """Example 3: Inspecting individual blocks."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Viewing Block Details")
    print("="*60)
    
    blockchain = Blockchain(difficulty=3)
    blockchain.add_transaction("Alice", "Bob", 100)
    blockchain.mine_pending_transactions("Miner1")
    
    # Get the latest block
    latest_block = blockchain.get_latest_block()
    
    print(f"\nLatest Block Details:")
    print(f"Index: {latest_block.index}")
    print(f"Timestamp: {latest_block.timestamp}")
    print(f"Number of transactions: {len(latest_block.transactions)}")
    print(f"Previous hash: {latest_block.previous_hash[:20]}...")
    print(f"Hash: {latest_block.hash[:20]}...")
    print(f"Nonce: {latest_block.nonce}")
    
    print(f"\nTransactions in this block:")
    for i, tx in enumerate(latest_block.transactions, 1):
        print(f"  {i}. {tx}")


def example_4_custom_mining():
    """Example 4: Understanding mining difficulty."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Mining Difficulty")
    print("="*60)
    
    print("\nCreating blockchains with different difficulties...\n")
    
    # Easy difficulty
    print("Difficulty 2 (Easy):")
    easy_chain = Blockchain(difficulty=2)
    easy_chain.add_transaction("Alice", "Bob", 50)
    easy_chain.mine_pending_transactions("Miner")
    print(f"Hash: {easy_chain.get_latest_block().hash}")
    print(f"Nonce: {easy_chain.get_latest_block().nonce}")
    
    # Medium difficulty
    print("\nDifficulty 3 (Medium):")
    medium_chain = Blockchain(difficulty=3)
    medium_chain.add_transaction("Alice", "Bob", 50)
    medium_chain.mine_pending_transactions("Miner")
    print(f"Hash: {medium_chain.get_latest_block().hash}")
    print(f"Nonce: {medium_chain.get_latest_block().nonce}")
    
    # Hard difficulty
    print("\nDifficulty 4 (Hard):")
    hard_chain = Blockchain(difficulty=4)
    hard_chain.add_transaction("Alice", "Bob", 50)
    hard_chain.mine_pending_transactions("Miner")
    print(f"Hash: {hard_chain.get_latest_block().hash}")
    print(f"Nonce: {hard_chain.get_latest_block().nonce}")
    
    print("\nNotice: Higher difficulty requires more attempts (higher nonce)!")


def example_5_validation():
    """Example 5: Chain validation and tampering detection."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Validation and Security")
    print("="*60)
    
    blockchain = Blockchain(difficulty=3)
    blockchain.add_transaction("Alice", "Bob", 100)
    blockchain.mine_pending_transactions("Miner1")
    
    print("\nOriginal blockchain:")
    print(f"Valid: {blockchain.is_chain_valid()}")
    
    # Try to tamper
    print("\nAttempting to change transaction amount...")
    blockchain.chain[1].transactions[0].amount = 999999
    
    print(f"Valid after tampering: {blockchain.is_chain_valid()}")
    print("\n⚠️  Tampering detected! The blockchain rejects invalid changes.")


if __name__ == "__main__":
    print("\n🔗 BLOCKCHAIN QUICK START EXAMPLES 🔗\n")
    
    examples = [
        ("Basic Usage", example_1_basic_usage),
        ("Multiple Blocks", example_2_multiple_blocks),
        ("Viewing Block Details", example_3_viewing_blocks),
        ("Mining Difficulty", example_4_custom_mining),
        ("Validation & Security", example_5_validation)
    ]
    
    print("Available examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    
    print("\nRunning all examples...\n")
    
    for name, example_func in examples:
        input(f"\nPress Enter to run: {name}...")
        example_func()
    
    print("\n" + "="*60)
    print("ALL EXAMPLES COMPLETE!")
    print("="*60)
    print("\nNext steps:")
    print("  • Modify these examples")
    print("  • Try different difficulty levels")
    print("  • Explore the source code")
    print("  • Run the full demo: python demo.py")
    print("  • Run tests: python tests.py")
