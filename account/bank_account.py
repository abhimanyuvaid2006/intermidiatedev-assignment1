"""This module defines the BankAccount class."""

from account.account_status import AccountStatus

__author__ = "Abhimanyu"
__version__ = "1.0.0"

class BankAccount():
    """Represents an account at a financial institution."""

    def __init__(
            self,
            account_id: int,
            balance: float,
            owner,
            status: AccountStatus): 
        """Initializes a new instance of the BankAccount class.

        Args:
            account_id (int): The unique identity of the account.
            balance (float): The balance of the account.
            owner (Client): The client who owns the account.
            status (AccountStatus): The status of the account.

        Raises:
            ValueError: Raised when the account_id is less than or equal
                to zero.
        """
        if account_id <= 0:
            raise ValueError("account_id must be a value greater than zero")

        self.__account_id = account_id
        self.__balance = balance
        self.__owner = owner
        self.__status = status

    @property
    def account_id(self) -> int:
        """Gets the unique identity of the account.

        Returns:
            int: The account id.
        """
        return self.__account_id

    @property
    def balance(self) -> float:
        """Gets the balance of the account.

        Returns:
            float: The account balance.
        """
        return self.__balance

    @property
    def owner(self):
        """Gets the client who owns the account.

        Returns:
            Client: The owner of the account.
        """
        return self.__owner

    @property
    def status(self) -> AccountStatus:
        """Gets the status of the account.

        Returns:
            AccountStatus: The status of the account.
        """
        return self.__status

    def update_balance(self, amount: float) -> None:
        """Updates the balance by adding the specified amount.

        Args:
            amount (float): The amount to add to the balance. A
                negative amount reduces the balance.
        """
        self.__balance += amount

    def deposit(self, amount: float) -> None:
        """Updates the balance by the specified amount.

        Args:
            amount (float): The amount to deposit.

        Raises:
            ValueError: Raised when the amount is less than zero.
        """
        if amount < 0:
            raise ValueError("amount must be a value greater than or equal to zero")

        self.update_balance(amount)

    def withdraw(self, amount: float) -> None:
        """Updates the balance by subtracting the specified amount.

        Args:
            amount (float): The amount to withdraw.

        Raises:
            ValueError: Raised when the amount is less than zero, or
                greater than the account balance.
        """
        if amount < 0:
            raise ValueError("amount must be a value greater than or equal to zero")

        if amount > self.__balance:
            raise ValueError("amount cannot exceed the account balance")

        self.update_balance(-amount)

    def __str__(self) -> str:
        """Returns the "informal" or nicely printable string
        representation of the object.

        Returns:
            str: The "informal" or nicely printable string
                representation of the object.
        """
        return f"Account Number: {self.__account_id} Balance: ${self.__balance:,.2f}"