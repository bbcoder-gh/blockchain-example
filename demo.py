"""
Interactive Blockchain Demo

This script demonstrates the key features of the blockchain implementation.
Run this to see the blockchain in action!
"""

from blockchain import Blockchain
import time


def print_header(text: str):
    """Print a formatted header."""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)


def demo_basic_blockchain():
    """Demonstrate basic blockchain functionality."""
    print_header("BASIC BLOCKCHAIN DEMO")
    
    # Create a new blockchain with difficulty 4
    print("\n1. Creating a new blockchain...")
    blockchain = Blockchain(difficulty=4, mining_reward=100)
    
    # Display initial state
    print("\n2. Initial blockchain state:")
    blockchain.display_chain()
    
    # Add some transactions
    print_header("ADDING TRANSACTIONS")
    print("\n3. Adding transactions to the pending pool...")
    blockchain.add_transaction("Alice", "Bob", 50)
    blockchain.add_transaction("Bob", "Charlie", 25)
    blockchain.add_transaction("Charlie", "Alice", 10)
    
    # Mine the first block
    print_header("MINING BLOCK 1")
    print("\n4. Mining block with pending transactions...")
    print("   (This may take a few seconds...)")
    start_time = time.time()
    blockchain.mine_pending_transactions("Miner1")
    mining_time = time.time() - start_time
    print(f"\n   Mining took {mining_time:.2f} seconds")
    
    # Check balances
    print_header("CHECKING BALANCES")
    print("\n5. Current balances:")
    print(f"   Alice:   {blockchain.get_balance('Alice')}")
    print(f"   Bob:     {blockchain.get_balance('Bob')}")
    print(f"   Charlie: {blockchain.get_balance('Charlie')}")
    print(f"   Miner1:  {blockchain.get_balance('Miner1')}")
    
    # Add more transactions
    print_header("ADDING MORE TRANSACTIONS")
    print("\n6. Adding more transactions...")
    blockchain.add_transaction("Alice", "Bob", 20)
    blockchain.add_transaction("Miner1", "Charlie", 50)
    
    # Mine another block
    print_header("MINING BLOCK 2")
    print("\n7. Mining another block...")
    blockchain.mine_pending_transactions("Miner2")
    
    # Display final state
    print_header("FINAL BLOCKCHAIN STATE")
    blockchain.display_chain()
    
    return blockchain


def demo_tampering(blockchain: Blockchain):
    """Demonstrate what happens when someone tries to tamper with the chain."""
    print_header("TAMPERING DETECTION DEMO")
    
    print("\n1. Current blockchain is valid:")
    print(f"   Valid: {blockchain.is_chain_valid()}")
    
    print("\n2. Attempting to tamper with block 1...")
    print("   (Changing a transaction amount...)")
    
    # Try to change a transaction in block 1
    if len(blockchain.chain) > 1 and blockchain.chain[1].transactions:
        original_amount = blockchain.chain[1].transactions[0].amount
        blockchain.chain[1].transactions[0].amount = 999999
        
        print(f"   Changed amount from {original_amount} to 999999")
        
        print("\n3. Checking if blockchain is still valid:")
        print(f"   Valid: {blockchain.is_chain_valid()}")
        
        print("\n   ❌ Tampering detected! The blockchain is no longer valid.")
        print("   This is because the block's hash no longer matches its content.")
        
        # Restore original amount
        blockchain.chain[1].transactions[0].amount = original_amount
        print("\n4. Restored original data. Chain is valid again:")
        print(f"   Valid: {blockchain.is_chain_valid()}")


def demo_difficulty():
    """Demonstrate how mining difficulty affects performance."""
    print_header("MINING DIFFICULTY DEMO")
    
    print("\nMining the same block with different difficulties...\n")
    
    for difficulty in [2, 3, 4, 5]:
        print(f"Difficulty {difficulty} (hash must start with {'0'*difficulty}):")
        
        # Create a small blockchain
        blockchain = Blockchain(difficulty=difficulty)
        blockchain.add_transaction("Alice", "Bob", 100)
        
        # Time the mining
        start_time = time.time()
        blockchain.mine_pending_transactions("Miner")
        mining_time = time.time() - start_time
        
        latest_block = blockchain.get_latest_block()
        print(f"  Time: {mining_time:.3f} seconds")
        print(f"  Nonce: {latest_block.nonce}")
        print(f"  Hash: {latest_block.hash[:20]}...")
        print()


def main():
    """Run all demos."""
    print("\n🔗 EDUCATIONAL BLOCKCHAIN DEMONSTRATION 🔗")
    print("\nThis demo will show you:")
    print("  • How blocks are created and mined")
    print("  • How transactions work")
    print("  • How tampering is detected")
    print("  • How mining difficulty affects performance")
    
    input("\nPress Enter to start...")
    
    # Run basic demo
    blockchain = demo_basic_blockchain()
    
    input("\nPress Enter to see tampering detection demo...")
    demo_tampering(blockchain)
    
    input("\nPress Enter to see mining difficulty demo...")
    demo_difficulty()
    
    print_header("DEMO COMPLETE")
    print("\n✅ Demo finished! Check out the code to see how it works.")
    print("\nKey files:")
    print("  • blockchain.py  - Main blockchain logic")
    print("  • block.py       - Block structure and mining")
    print("  • transaction.py - Transaction handling")
    print("\nTry modifying the code and running this demo again!")


if __name__ == "__main__":
    main()
