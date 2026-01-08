from PyQt6.QtWidgets import QPlainTextEdit
from PyQt6.QtGui import QTextCursor
from PyQt6.QtCore import Qt, pyqtSignal


class ConsoleWidget(QPlainTextEdit):
    # Signal to notify the main window that a command was run
    commandExecuted = pyqtSignal(str)

    def __init__(self, interpreter):
        super().__init__()
        self.interpreter = interpreter

        self.setStyleSheet("""
            background-color: #ffffff; 
            color: #000000; 
            font-family: 'Consolas', 'Monaco', monospace;
            font-size: 11pt;
            border: 1px solid #cccccc;
        """)

        self.appendPlainText(">> NeoLab v1.0 Ready.")
        self.appendPlainText(">> ")

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            cursor = self.textCursor()
            cursor.movePosition(QTextCursor.MoveOperation.End)

            lines = self.toPlainText().split('\n')
            current_line = lines[-1].replace('>> ', '').strip()

            if current_line:
                output = self.interpreter.execute(current_line)
                if output:
                    self.appendPlainText(output.strip())
                # Emit signal so the Variable Explorer can refresh
                self.commandExecuted.emit(current_line)

            self.appendPlainText(">> ")
            return

        super().keyPressEvent(event)
