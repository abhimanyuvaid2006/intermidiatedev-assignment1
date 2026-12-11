"""This module defines the Client class."""

from email_validator import validate_email, EmailNotValidError

__author__ = "Abhimanyu"
__version__ = "1.0.0"

class Client():
    """Represents a client of a financial institution."""

    def __init__(
            self,
            client_id: int,
            name: str,
            email_address: str): 
        """Initializes a new instance of the Client class.

        Args:
            client_id (int): The unique identity of the client.
            name (str): The name of the client.
            email_address (str): The email address of the client.

        Raises:
            ValueError: Raised when
                - the client_id is less than or equal to zero
                - the name is an empty string
            EmailNotValidError: Raised when the email_address is not a
                valid email address.
        """
        if client_id <= 0:
            raise ValueError("client_id must be a value greater than zero")

        name = name.strip()
        if len(name) == 0:
            raise ValueError("name cannot be an empty string")

        validated_email = validate_email(email_address, check_deliverability=False)
        email_address = validated_email.normalized

        self.__client_id = client_id
        self.__name = name
        self.__email_address = email_address

    @property
    def client_id(self) -> int:
        """Gets the unique identity of the client.

        Returns:
            int: The client id.
        """
        return self.__client_id

    @property
    def name(self) -> str:
        """Gets the name of the client.

        Returns:
            str: The client's name.
        """
        return self.__name

    @property
    def email_address(self) -> str:
        """Gets the email address of the client.

        Returns:
            str: The client's email address.
        """
        return self.__email_address

    @email_address.setter
    def email_address(self, email_address: str) -> None:
        """Sets the email address of the client.

        Args:
            email_address (str): The new email address.

        Raises:
            EmailNotValidError: Raised when the email_address is not a
                valid email address.
        """
        validated_email = validate_email(email_address, check_deliverability=False)
        self.__email_address = validated_email.normalized

    def __str__(self) -> str:
        """Returns the "informal" or nicely printable string
        representation of the object.

        Returns:
            str: The "informal" or nicely printable string
                representation of the object.
        """
        return f"{self.__name} [{self.__client_id}] - {self.__email_address}"