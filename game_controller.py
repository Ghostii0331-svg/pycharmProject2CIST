"""
AI assistance disclosure:
Some portions of structure and setup were assisted using AI.
"""

"""Application logic for Project Game Controller."""

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QKeyEvent
from PyQt6.QtWidgets import QMainWindow

from gui import Ui_MainWindow


class Logic(QMainWindow, Ui_MainWindow):
    """Handle button clicks and keyboard controls."""

    def __init__(self) -> None:
        """Initialize the window, variables, and signal connections."""
        super().__init__()
        self.setupUi(self)

        self.x_position: int = 0
        self.y_position: int = 0
        self.started: bool = False
        self.status_message: str = "Not started."

        self.startButton.clicked.connect(self.start_controller)
        self.stopButton.clicked.connect(self.stop_controller)
        self.upButton.clicked.connect(self.move_up)
        self.downButton.clicked.connect(self.move_down)
        self.leftButton.clicked.connect(self.move_left)
        self.rightButton.clicked.connect(self.move_right)
        self.jumpButton.clicked.connect(self.jump)
        self.crouchButton.clicked.connect(self.crouch)
        self.sprintButton.clicked.connect(self.sprint)

        self.update_labels()

    def update_labels(self) -> None:
        """Update the labels on the window."""
        self.positionLabel.setText(
            f"Position: ({self.x_position}, {self.y_position})"
        )
        self.statusLabel.setText(f"Status: {self.status_message}")

    def start_controller(self) -> None:
        """Start the controller."""
        self.started = True
        self.status_message = "Controller started."
        self.update_labels()

    def stop_controller(self) -> None:
        """Stop the controller."""
        self.started = False
        self.status_message = "Controller stopped."
        self.update_labels()

    def move_up(self) -> None:
        """Move up one position."""
        if self.started:
            self.y_position += 1
            self.status_message = "Moved up."
        else:
            self.status_message = "Start first."
        self.update_labels()

    def move_down(self) -> None:
        """Move down one position."""
        if self.started:
            self.y_position -= 1
            self.status_message = "Moved down."
        else:
            self.status_message = "Start first."
        self.update_labels()

    def move_left(self) -> None:
        """Move left one position."""
        if self.started:
            self.x_position -= 1
            self.status_message = "Moved left."
        else:
            self.status_message = "Start first."
        self.update_labels()

    def move_right(self) -> None:
        """Move right one position."""
        if self.started:
            self.x_position += 1
            self.status_message = "Moved right."
        else:
            self.status_message = "Start first."
        self.update_labels()

    def jump(self) -> None:
        """Perform the jump action."""
        if self.started:
            self.status_message = "Jumped."
        else:
            self.status_message = "Start first."
        self.update_labels()

    def crouch(self) -> None:
        """Perform the crouch action."""
        if self.started:
            self.status_message = "Crouching."
        else:
            self.status_message = "Start first."
        self.update_labels()

    def sprint(self) -> None:
        """Perform the sprint action."""
        if self.started:
            self.status_message = "Sprinting."
        else:
            self.status_message = "Start first."
        self.update_labels()

    def keyPressEvent(self, event: QKeyEvent) -> None:
        """Handle keyboard controls."""
        if event.key() == Qt.Key.Key_W:
            self.move_up()
        elif event.key() == Qt.Key.Key_S:
            self.move_down()
        elif event.key() == Qt.Key.Key_A:
            self.move_left()
        elif event.key() == Qt.Key.Key_D:
            self.move_right()
        elif event.key() == Qt.Key.Key_Space:
            self.jump()
        elif event.key() == Qt.Key.Key_C:
            self.crouch()
        elif event.key() == Qt.Key.Key_X:
            self.sprint()
        else:
            super().keyPressEvent(event)