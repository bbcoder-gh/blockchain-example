"""
Transaction Module

Represents a simple transaction between two parties.
In a real blockchain, transactions would include digital signatures for verification.
"""


class Transaction:
    """
    Represents a transaction between two parties.
    
    Attributes:
        sender (str): The address/name of the sender
        recipient (str): The address/name of the recipient
        amount (float): The amount being transferred
    """
    
    def __init__(self, sender: str, recipient: str, amount: float):
        """
        Initialize a new transaction.
        
        Args:
            sender: Who is sending the funds
            recipient: Who is receiving the funds
            amount: How much is being transferred
        """
        self.sender = sender
        self.recipient = recipient
        self.amount = amount
    
    def __repr__(self) -> str:
        """String representation of the transaction."""
        return f"{self.sender} -> {self.recipient}: {self.amount}"
    
    def to_dict(self) -> dict:
        """
        Convert transaction to dictionary format.
        Useful for hashing and serialization.
        
        Returns:
            Dictionary representation of the transaction
        """
        return {
            'sender': self.sender,
            'recipient': self.recipient,
            'amount': self.amount
        }
