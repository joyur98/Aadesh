import sys

from PySide6.QtCore import QThread, Qt, Signal
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
                               QMessageBox, QPushButton, QTextEdit,
                               QVBoxLayout, QWidget)

from agent.controller import run
from voice.recorder import Recorder
from voice.stt import transcribe
from voice.tts import speak


class Worker(QThread):
    """Runs speech and model work off the interface thread."""
    heard = Signal(str)
    replied = Signal(str)
    ask = Signal(str)

    def __init__(self, text=None, audio=None):
        super().__init__()
        self.text, self.audio, self.answer = text, audio, False

    def confirm(self, question):
        self.ask.emit(question)  # waits until the window has answered
        return self.answer

    def run(self):
        try:
            text = self.text or transcribe(self.audio)
            if not text:
                self.replied.emit("I did not hear anything.")
                return
            self.heard.emit(text)
            reply = run(text, self.confirm)[0]
            self.replied.emit(reply)
            speak(reply)
        except Exception as error:
            self.replied.emit(f"Error: {error}")


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aadesh")
        self.resize(480, 520)
        self.log = QTextEdit(readOnly=True)
        self.status = QLabel("Ready")
        self.box = QLineEdit(placeholderText="Type a command and press Enter")
        self.send = QPushButton("Send")
        self.mic = QPushButton("Speak")
        row = QHBoxLayout()
        for widget in (self.box, self.send, self.mic):
            row.addWidget(widget)
        layout = QVBoxLayout(self)
        for item in (self.log, self.status):
            layout.addWidget(item)
        layout.addLayout(row)
        self.box.returnPressed.connect(self.send_text)
        self.send.clicked.connect(self.send_text)
        self.mic.clicked.connect(self.toggle_mic)
        self.recorder, self.recording = Recorder(), False

    def send_text(self):
        text = self.box.text().strip()
        if text and self.send.isEnabled():
            self.box.clear()
            self.start(Worker(text=text))

    def toggle_mic(self):
        if not self.recording:
            self.recorder.start()
            self.mic.setText("Stop")
            self.status.setText("Listening")
            self.send.setEnabled(False)
        else:
            self.mic.setText("Speak")
            self.start(Worker(audio=self.recorder.stop()))
        self.recording = not self.recording

    def start(self, worker):
        self.worker = worker
        worker.heard.connect(lambda t: self.log.append(f"You: {t}"))
        worker.replied.connect(lambda t: self.log.append(f"Aadesh: {t}"))
        worker.ask.connect(self.show_question,
                           Qt.ConnectionType.BlockingQueuedConnection)
        worker.finished.connect(self.done)
        self.send.setEnabled(False)
        self.mic.setEnabled(False)
        self.status.setText("Working")
        self.showMinimized()  # give focus back to the previous window
        worker.start()

    def show_question(self, question):
        answer = QMessageBox.question(self, "Confirm", question)
        self.worker.answer = answer == QMessageBox.StandardButton.Yes

    def done(self):
        self.showNormal()
        self.send.setEnabled(True)
        self.mic.setEnabled(True)
        self.status.setText("Ready")


app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
