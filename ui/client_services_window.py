"""Defines the ClientServicesWindow class."""

from ui.base.main_window import MainWindow

__author__ = "Abhimanyu"
__version__ = "1.0.0"

class ClientServicesWindow(MainWindow):
    """Represents a window for looking up clients and their accounts."""

    def __init__(self) -> None:
        """Initializes a new instance of the ClientServicesWindow class."""

        super().__init__()

        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
        self.__clients = self.__load_client_data()
        self.__initialize_widgets()

    def __initialize_widgets(self) -> None:
        """Init the widgets in the window"""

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