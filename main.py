"""
AI assistance disclosure:
Some portions of structure and setup were assisted using AI.
"""

"""Start the Project Game Controller application."""

from game_controller import *
from PyQt6.QtWidgets import QApplication


def main() -> None:
    """Create the application and show the main window."""
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == "__main__":
    main()
