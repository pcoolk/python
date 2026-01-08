import sys
import numpy as np
from PyQt6.QtWidgets import (QApplication, QMainWindow, QSplitter, QVBoxLayout,
                             QWidget, QTableWidget, QTableWidgetItem, QHeaderView,
                             QLabel, QListWidget)
from PyQt6.QtCore import Qt
from core.interpreter import NeoLabInterpreter
from ui.widgets.console import ConsoleWidget


class NeoLabApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NeoLab - Virtual Workbench")
        self.resize(1200, 800)

        self.interpreter = NeoLabInterpreter()

        # Main horizontal splitter (Side Panel | Command Window)
        self.main_splitter = QSplitter(Qt.Orientation.Horizontal)
        self.setCentralWidget(self.main_splitter)

        # --- LEFT SIDE: Side Panel (Workspace & History) ---
        self.side_panel = QSplitter(Qt.Orientation.Vertical)

        # 1. Variable Workspace
        self.workspace_container = QWidget()
        ws_layout = QVBoxLayout(self.workspace_container)
        ws_layout.addWidget(QLabel("<b>Workspace</b>"))
        self.var_table = QTableWidget(0, 3)
        self.var_table.setHorizontalHeaderLabels(["Name", "Value", "Size"])
        self.var_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        ws_layout.addWidget(self.var_table)

        # 2. Command History
        self.history_container = QWidget()
        hist_layout = QVBoxLayout(self.history_container)
        hist_layout.addWidget(QLabel("<b>Command History</b>"))
        self.history_list = QListWidget()
        hist_layout.addWidget(self.history_list)

        self.side_panel.addWidget(self.workspace_container)
        self.side_panel.addWidget(self.history_container)

        # --- RIGHT SIDE: Command Window ---
        self.console = ConsoleWidget(self.interpreter)
        self.console.commandExecuted.connect(self.update_ui)

        # Add to main splitter
        self.main_splitter.addWidget(self.side_panel)
        self.main_splitter.addWidget(self.console)

        # Set initial sizes (Side panel 30%, Console 70%)
        self.main_splitter.setSizes([300, 700])

    def update_ui(self, last_command):
        """Refreshes the Variable Table and History List."""
        # Update History
        self.history_list.addItem(last_command)
        self.history_list.scrollToBottom()

        # Update Workspace Table
        variables = self.interpreter.get_variables()
        self.var_table.setRowCount(len(variables))

        for row, (name, val) in enumerate(variables.items()):
            # Name
            self.var_table.setItem(row, 0, QTableWidgetItem(name))

            # Value (formatted)
            val_str = str(val) if not isinstance(val, np.ndarray) else "Matrix"
            self.var_table.setItem(row, 1, QTableWidgetItem(val_str))

            # Size
            size_str = str(np.shape(val)) if hasattr(val, 'shape') else "1x1"
            self.var_table.setItem(row, 2, QTableWidgetItem(size_str))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")  # Clean, modern look
    window = NeoLabApp()
    window.show()
    sys.exit(app.exec())
