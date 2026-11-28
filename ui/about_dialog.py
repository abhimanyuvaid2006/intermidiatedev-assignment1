"""Defines the AboutDialog class."""

from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QLabel,QPushButton)

__author__ = "Abhimanyu"
__version__ = "1.0.0"

class AboutDialog(QDialog):
    """Represents a dialog window displaying information about the
    application.
    """

    def __init__(self) -> None:
        """Initializes a new instance of the AboutDialog class."""

        super().__init__()

        self.setWindowTitle("About Yarrow-Mullein Bank")
        self.setFixedWidth(400)
        self.setFixedHeight(260)
        self.setModal(True)
        self.__initialize_widgets()

    def __initialize_widgets(self) -> None:
        """Initialize the widgets found on AboutDialog"""

        layout = QVBoxLayout(self)

        name_label = QLabel("Yarrow-Mullein Bank :: Client Services")
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        name_label.setStyleSheet("font-size: 16px; font-weight: bold")

        version_label = QLabel("Version 1.0.0")
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        author_label = QLabel("Created by Abhimanyu")
        author_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        email_label = QLabel("avaid@rrc.ca")
        email_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        course_label = QLabel("Red River College Polytechnic\nCOMP-2327")
        course_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        course_label.setStyleSheet("color: gray")

        ok_button = QPushButton("OK")
        ok_button.setFixedWidth(100)
        ok_button.setDefault(True)
        ok_button.clicked.connect(self.__on_ok_button_clicked)

        layout.addWidget(name_label)
        layout.addWidget(version_label)
        layout.addStretch()
        layout.addWidget(author_label)
        layout.addWidget(email_label)
        layout.addWidget(course_label)
        layout.addStretch()
        layout.addWidget(ok_button)

    @Slot()
    def __on_ok_button_clicked(self) -> None:
        """Handles the clicked event of the ok button."""

        self.accept()