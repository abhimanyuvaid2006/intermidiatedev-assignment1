"""This module defines the AccountStatus enumeration."""

from enum import Enum, auto

__author__ = "Abhimanyu"
__version__ = "1.0.0"

class AccountStatus(Enum):
    """Represents the status of a bank account"""

    ACTIVE = auto()

    INACTIVE = auto()

    CLOSED = auto()
    
    FROZEN = auto()