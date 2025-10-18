"""
Blockchain Unit Tests

Comprehensive tests for the blockchain implementation.
Run with: python tests.py
"""

import unittest
from blockchain import Blockchain
from block import Block
from transaction import Transaction


class TestTransaction(unittest.TestCase):
    """Test the Transaction class."""
    
    def test_transaction_creation(self):
        """Test creating a transaction."""
        tx = Transaction("Alice", "Bob", 50)
        self.assertEqual(tx.sender, "Alice")
        self.assertEqual(tx.recipient, "Bob")
        self.assertEqual(tx.amount, 50)
    
    def test_transaction_to_dict(self):
        """Test converting transaction to dictionary."""
        tx = Transaction("Alice", "Bob", 50)
        tx_dict = tx.to_dict()
        self.assertEqual(tx_dict['sender'], "Alice")
        self.assertEqual(tx_dict['recipient'], "Bob")
        self.assertEqual(tx_dict['amount'], 50)
    
    def test_transaction_repr(self):
        """Test transaction string representation."""
        tx = Transaction("Alice", "Bob", 50)
        self.assertIn("Alice", str(tx))
        self.assertIn("Bob", str(tx))
        self.assertIn("50", str(tx))


class TestBlock(unittest.TestCase):
    """Test the Block class."""
    
    def test_block_creation(self):
        """Test creating a block."""
        transactions = [Transaction("Alice", "Bob", 50)]
        block = Block(1, transactions, "previous_hash")
        
        self.assertEqual(block.index, 1)
        self.assertEqual(len(block.transactions), 1)
        self.assertEqual(block.previous_hash, "previous_hash")
        self.assertIsNotNone(block.hash)
        self.assertEqual(block.nonce, 0)
    
    def test_block_hash_calculation(self):
        """Test that hash calculation is consistent."""
        transactions = [Transaction("Alice", "Bob", 50)]
        block = Block(1, transactions, "previous_hash", timestamp=1234567890)
        
        hash1 = block.calculate_hash()
        hash2 = block.calculate_hash()
        
        self.assertEqual(hash1, hash2)
    
    def test_block_hash_changes_with_data(self):
        """Test that changing block data changes the hash."""
        transactions = [Transaction("Alice", "Bob", 50)]
        block = Block(1, transactions, "previous_hash", timestamp=1234567890)
        
        original_hash = block.hash
        block.nonce = 1
        new_hash = block.calculate_hash()
        
        self.assertNotEqual(original_hash, new_hash)
    
    def test_mine_block(self):
        """Test mining a block with Proof of Work."""
        transactions = [Transaction("Alice", "Bob", 50)]
        block = Block(1, transactions, "previous_hash")
        
        difficulty = 3
        block.mine_block(difficulty)
        
        # Check that the hash starts with required zeros
        self.assertTrue(block.hash.startswith("0" * difficulty))
        # Check that nonce was incremented
        self.assertGreater(block.nonce, 0)


class TestBlockchain(unittest.TestCase):
    """Test the Blockchain class."""
    
    def setUp(self):
        """Create a fresh blockchain for each test."""
        self.blockchain = Blockchain(difficulty=2)
    
    def test_genesis_block_creation(self):
        """Test that genesis block is created properly."""
        self.assertEqual(len(self.blockchain.chain), 1)
        genesis = self.blockchain.chain[0]
        self.assertEqual(genesis.index, 0)
        self.assertEqual(genesis.previous_hash, "0")
        self.assertEqual(len(genesis.transactions), 0)
    
    def test_get_latest_block(self):
        """Test getting the latest block."""
        latest = self.blockchain.get_latest_block()
        self.assertEqual(latest, self.blockchain.chain[-1])
    
    def test_add_transaction(self):
        """Test adding a transaction."""
        initial_count = len(self.blockchain.pending_transactions)
        self.blockchain.add_transaction("Alice", "Bob", 50)
        self.assertEqual(len(self.blockchain.pending_transactions), initial_count + 1)
    
    def test_mine_pending_transactions(self):
        """Test mining a block with pending transactions."""
        # Add transactions
        self.blockchain.add_transaction("Alice", "Bob", 50)
        self.blockchain.add_transaction("Bob", "Charlie", 25)
        
        # Mine block
        initial_length = len(self.blockchain.chain)
        self.blockchain.mine_pending_transactions("Miner1")
        
        # Check that chain grew
        self.assertEqual(len(self.blockchain.chain), initial_length + 1)
        
        # Check that new block has transactions
        new_block = self.blockchain.get_latest_block()
        self.assertEqual(len(new_block.transactions), 2)
        
        # Check that pending transactions now contains reward
        self.assertEqual(len(self.blockchain.pending_transactions), 1)
        reward_tx = self.blockchain.pending_transactions[0]
        self.assertEqual(reward_tx.sender, "System")
        self.assertEqual(reward_tx.recipient, "Miner1")
    
    def test_chain_validation(self):
        """Test that a valid chain is recognized as valid."""
        self.blockchain.add_transaction("Alice", "Bob", 50)
        self.blockchain.mine_pending_transactions("Miner1")
        
        self.assertTrue(self.blockchain.is_chain_valid())
    
    def test_tampering_detection(self):
        """Test that tampering is detected."""
        # Create a valid chain
        self.blockchain.add_transaction("Alice", "Bob", 50)
        self.blockchain.mine_pending_transactions("Miner1")
        
        # Verify it's valid
        self.assertTrue(self.blockchain.is_chain_valid())
        
        # Tamper with a transaction
        self.blockchain.chain[1].transactions[0].amount = 999
        
        # Should now be invalid
        self.assertFalse(self.blockchain.is_chain_valid())
    
    def test_balance_calculation(self):
        """Test calculating balances."""
        # Add and mine transactions
        self.blockchain.add_transaction("Alice", "Bob", 50)
        self.blockchain.add_transaction("Alice", "Charlie", 30)
        self.blockchain.mine_pending_transactions("Miner1")
        
        # Mine another block to confirm miner reward
        self.blockchain.mine_pending_transactions("Miner2")
        
        # Check balances
        alice_balance = self.blockchain.get_balance("Alice")
        bob_balance = self.blockchain.get_balance("Bob")
        charlie_balance = self.blockchain.get_balance("Charlie")
        miner1_balance = self.blockchain.get_balance("Miner1")
        
        self.assertEqual(alice_balance, -80)  # Sent 50 + 30
        self.assertEqual(bob_balance, 50)
        self.assertEqual(charlie_balance, 30)
        self.assertEqual(miner1_balance, 100)  # Mining reward
    
    def test_multiple_blocks(self):
        """Test creating multiple blocks."""
        # Mine several blocks
        for i in range(3):
            self.blockchain.add_transaction(f"Person{i}", f"Person{i+1}", 10)
            self.blockchain.mine_pending_transactions(f"Miner{i}")
        
        # Check chain length (genesis + 3 mined blocks)
        self.assertEqual(len(self.blockchain.chain), 4)
        
        # Verify chain is valid
        self.assertTrue(self.blockchain.is_chain_valid())
        
        # Verify blocks are linked properly
        for i in range(1, len(self.blockchain.chain)):
            current = self.blockchain.chain[i]
            previous = self.blockchain.chain[i-1]
            self.assertEqual(current.previous_hash, previous.hash)


class TestProofOfWork(unittest.TestCase):
    """Test Proof of Work mechanism."""
    
    def test_different_difficulties(self):
        """Test that higher difficulty requires more work."""
        transactions = [Transaction("Alice", "Bob", 50)]
        
        # Test with difficulty 2
        block1 = Block(1, transactions, "prev", timestamp=1234567890)
        block1.mine_block(2)
        nonce1 = block1.nonce
        
        # Test with difficulty 3
        block2 = Block(1, transactions, "prev", timestamp=1234567890)
        block2.mine_block(3)
        nonce2 = block2.nonce
        
        # Higher difficulty should require more attempts (higher nonce)
        self.assertGreater(nonce2, nonce1)
    
    def test_hash_meets_difficulty(self):
        """Test that mined blocks meet difficulty requirement."""
        blockchain = Blockchain(difficulty=4)
        blockchain.add_transaction("Alice", "Bob", 50)
        blockchain.mine_pending_transactions("Miner")
        
        latest_block = blockchain.get_latest_block()
        self.assertTrue(latest_block.hash.startswith("0000"))


def run_tests():
    """Run all tests with verbose output."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestTransaction))
    suite.addTests(loader.loadTestsFromTestCase(TestBlock))
    suite.addTests(loader.loadTestsFromTestCase(TestBlockchain))
    suite.addTests(loader.loadTestsFromTestCase(TestProofOfWork))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✅ All tests passed!")
    else:
        print("\n❌ Some tests failed.")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
