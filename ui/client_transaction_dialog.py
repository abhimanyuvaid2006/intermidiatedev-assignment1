"""Defines the ClientTransactionDialog class."""

from decimal import Decimal, InvalidOperation

from PySide6.QtCore import Slot
from PySide6.QtWidgets import QMessageBox

from account.bank_account import BankAccount
from ui.base.transaction_dialog import TransactionDialog

__author__ = "Abhimanyu"
__version__ = "1.0.0"

class ClientTransactionDialog(TransactionDialog):
    """Represents a dialog window for processing a transaction against
    a bank account.
    """

    def __init__(self, account: BankAccount) -> None:
        """Initializes a new instance of the ClientTransactionDialog class.

        Args:
            account (BankAccount): The account being processed.
        """

        super().__init__()

        self.__account = account
        self.setWindowTitle("Yarrow-Mullein Bank :: Account Transaction")
        self.__initialize_widgets()

    def __initialize_widgets(self) -> None:
        """Initialize the widgets found on ClientTransactionDialog"""

        account = self.__account

        self._account_number_label.setText(str(account.account_id))
        self._current_balance_label.setText(f"${account.balance:,.2f}")

        self._transaction_type_combobox.setCurrentIndex(-1)
        self._transaction_type_combobox.setFocus()
        self._amount_line_edit.setText("")
        self._transaction_error_label.setText("")

        self._process_transaction_button.clicked.connect(self.__on_process_button_clicked)

    def __process_transaction(self, transaction_type: str, amount: Decimal) -> None:
        """Processes the transaction against the account.

        Args:
            transaction_type (str): The type of transaction.
            amount (Decimal): The amount of the transaction.
        """

        try:
            if transaction_type == "Deposit":
                self.__account.deposit(amount)
            else:
                self.__account.withdraw(amount)

            self.done(0)
        except ValueError:
            message_box = QMessageBox()
            message_box.setWindowTitle("Transaction Error!")
            message_box.setText("An error occurred while processing the transaction.")
            message_box.setIcon(QMessageBox.Icon.Critical)

            message_box.exec()

            self.done(1)

    @Slot()
    def __on_process_button_clicked(self) -> None:
        """Handles the clicked event of the process button"""

        transaction_type = self._transaction_type_combobox.currentText()

        try:
            amount = Decimal(self._amount_line_edit.text().strip())
        except InvalidOperation:
            amount = None

        if self._transaction_type_combobox.currentIndex() == -1:
            self._transaction_error_label.setText("Please choose a transaction type.")
        elif amount is None or not amount.is_finite() or amount <= Decimal('0'):
            self._transaction_error_label.setText("Please enter a valid amount.")
        else:
            self._transaction_error_label.setText("")

            message_box = QMessageBox()
            message_box.setWindowTitle("Process Transaction")
            message_box.setText(f"{transaction_type} ${amount:,.2f}\n"
                                f"Complete this transaction?")
            message_box.setIcon(QMessageBox.Icon.Question)
            message_box.setStandardButtons(QMessageBox.StandardButton.Yes |
                                           QMessageBox.StandardButton.No |
                                           QMessageBox.StandardButton.Cancel)
            message_box.setDefaultButton(QMessageBox.StandardButton.Cancel)

            answer = message_box.exec()

            if answer == QMessageBox.StandardButton.No:
                self.reject()
            elif answer == QMessageBox.StandardButton.Yes:
                self.__process_transaction(transaction_type, amount)