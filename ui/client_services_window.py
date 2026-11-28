"""Defines the ClientServicesWindow class."""

from decimal import Decimal

from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import QTableWidgetItem

from account.account_status import AccountStatus
from account.bank_account import BankAccount
from account.client import Client
from ui.about_dialog import AboutDialog
from ui.base.main_window import MainWindow
from ui.client_transaction_dialog import ClientTransactionDialog

__author__ = "Abhimanyu"
__version__ = "1.0.0"

class ClientServicesWindow(MainWindow):
    """Represents a window for looking up clients and their accounts."""

    ACCOUNT_STATUSES = {
        "1": AccountStatus.ACTIVE,
        "2": AccountStatus.INACTIVE,
        "3": AccountStatus.CLOSED,
        "4": AccountStatus.FROZEN
    }
    """Maps the status digit in the account data to an AccountStatus"""

    def __init__(self) -> None:
        """Initializes a new instance of the ClientServicesWindow class."""

        super().__init__()

        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
        self.__clients = self.__load_client_data()
        self.__current_client = None
        self.__initialize_widgets()

    def __initialize_widgets(self) -> None:
        """Init the widgets in the window"""

        # handle client search
        self._client_number_line_edit.textChanged.connect(self.__on_client_number_changed)
        self._search_button.clicked.connect(self.__on_search_button_clicked)

        # handle account table
        self._account_table.cellDoubleClicked.connect(self.__on_account_double_clicked)

        # handle menu actions
        self._exit_action.triggered.connect(self.__on_exit_action_triggered)
        self._clear_action.triggered.connect(self.__on_clear_action_triggered)
        self._about_action.triggered.connect(self.__on_about_action_triggered)

        self.__reset_user_interface()

    def __reset_user_interface(self) -> None:
        """Sets the widgets to their initial state."""

        self._name_label.setText("")
        self._email_label.setText("")
        self._search_error_label.setText("")
        self._search_error_label.setVisible(False)

        self._search_button.setEnabled(True)
        self._account_table.setRowCount(0)

        self._client_number_line_edit.setFocus()

    def __add_account_row(self, account: list[str]) -> None:
        """Adds a row to the accounts table.

        Args:
            account (list[str]): The account data for the row.
        """

        row = self._account_table.rowCount()
        self._account_table.insertRow(row)

        number_item = QTableWidgetItem(account[0])
        number_item.setTextAlignment(Qt.AlignmentFlag.AlignLeft |
                                     Qt.AlignmentFlag.AlignVCenter)

        balance_item = QTableWidgetItem(f"${Decimal(account[2]):,.2f}")
        balance_item.setTextAlignment(Qt.AlignmentFlag.AlignRight |
                                      Qt.AlignmentFlag.AlignVCenter)

        status = self.ACCOUNT_STATUSES[account[3]]
        status_item = QTableWidgetItem(status.name)
        status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

        self._account_table.setItem(row, 0, number_item)
        self._account_table.setItem(row, 1, balance_item)
        self._account_table.setItem(row, 2, status_item)

    @Slot()
    def __on_client_number_changed(self) -> None:
        """Handles the textChanged event of the client number line edit."""

        self.__reset_user_interface()

    @Slot()
    def __on_search_button_clicked(self) -> None:
        """Handles the clicked event of the search button."""

        self._client_number_line_edit.setFocus()
        self._client_number_line_edit.selectAll()

        client_number = self._client_number_line_edit.text().strip()
        found_client = None

        for client in self.__clients:
            if client[0] == client_number:
                found_client = client

        if not found_client:
            self._search_error_label.setText("Client not found")
            self._search_error_label.setVisible(True)
        else:
            self._search_button.setEnabled(False)
            self.__current_client = found_client
            self._name_label.setText(f"{found_client[1]} {found_client[2]}")
            self._email_label.setText(found_client[3])

            for account in found_client[4]:
                self.__add_account_row(account)

    @Slot(int, int)
    def __on_account_double_clicked(self, row: int, column: int) -> None:
        """Handles the cellDoubleClicked event of the account table.

        Args:
            row (int): The row that was double clicked.
            column (int): The column that was double clicked.
        """

        client_data = self.__current_client
        account_data = client_data[4][row]

        status = self.ACCOUNT_STATUSES[account_data[3]]

        if status == AccountStatus.ACTIVE:
            client = Client(int(client_data[0]),
                            f"{client_data[1]} {client_data[2]}",
                            client_data[3])
            account = BankAccount(int(account_data[0]),
                                  Decimal(account_data[2]),
                                  client,
                                  status)

            dialog = ClientTransactionDialog(account)
            result = dialog.exec() # opens the dialog

            if result == 0:
                account_data[2] = str(account.balance)
                balance_item = self._account_table.item(row, 1)
                balance_item.setText(f"${account.balance:,.2f}")

    @Slot()
    def __on_exit_action_triggered(self) -> None:
        """Handles the triggered event of the exit action."""

        self.close()

    @Slot()
    def __on_clear_action_triggered(self) -> None:
        """Handles the triggered event of the clear action."""

        self._client_number_line_edit.setText("")
        self.__reset_user_interface()

    @Slot()
    def __on_about_action_triggered(self) -> None:
        """Handles the triggered event of the about action."""

        dialog = AboutDialog()
        dialog.exec() # opens the dialog

    def __load_client_data(self) -> list[list]:
        """Loads client data.

        Returns:
            list[list]: A list of clients and their accounts.
        """

        clients = []

        clients.append(["1", "Jane", "Doe", "jane.doe@gmail.com", [["1001", "1", "2500.00", "1"]]])
        clients.append(["2", "Marcus", "Reid", "marcus.reid@gmail.com", [["2001", "2", "10450.75", "1"], ["2002", "2", "0.00", "2"], ["2003", "2", "125.10", "3"]]])
        clients.append(["3", "Priya", "Nair", "priya.nair@gmail.com", [["3001", "3", "780.00", "1"], ["3002", "3", "5200.40", "4"]]])
        clients.append(["4", "Tom", "Baker", "tom.baker@gmail.com", [["4001", "4", "315.55", "1"], ["4002", "4", "42000.00", "1"]]])
        clients.append(["5", "Linda", "Eck", "linda.eck@gmail.com", [["5001", "5", "9800.20", "1"]]])
        clients.append(["6", "Chris", "Mullin", "chris.mullin@gmail.com", [["6001", "6", "150.00", "1"], ["6002", "6", "0.00", "2"]]])

        return clients