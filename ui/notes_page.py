from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QDialog,
    QLineEdit,
    QTextEdit,
    QHBoxLayout,
    QMessageBox,
)
from models.database import Session
from models.note import Note
from datetime import datetime


class NotesPage(QWidget):
    def __init__(self):
        super().__init__()
        self.session = Session()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("🗒️ Notizen"))

        self.note_list = QListWidget()
        layout.addWidget(self.note_list)

        add_btn = QPushButton("➕ Neue Notiz")
        add_btn.clicked.connect(self.create_note)
        layout.addWidget(add_btn)

        self.setLayout(layout)
        self.load_notes()

    def load_notes(self):
        self.note_list.clear()
        notes = self.session.query(Note).order_by(Note.created_at.desc()).all()
        for note in notes:
            item = QListWidgetItem()
            widget = self.build_note_card(note)
            item.setSizeHint(widget.sizeHint())
            self.note_list.addItem(item)
            self.note_list.setItemWidget(item, widget)

    def build_note_card(self, note):
        widget = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"📌 {note.title}"))
        layout.addWidget(QLabel(f"🕒 {note.created_at.strftime('%Y-%m-%d %H:%M')}"))
        layout.addWidget(QLabel(note.content))

        btns = QHBoxLayout()
        edit_btn = QPushButton("✏️ Bearbeiten")
        delete_btn = QPushButton("🗑️ Löschen")
        edit_btn.clicked.connect(lambda: self.edit_note(note))
        delete_btn.clicked.connect(lambda: self.delete_note(note))
        btns.addWidget(edit_btn)
        btns.addWidget(delete_btn)
        layout.addLayout(btns)

        widget.setLayout(layout)
        widget.setStyleSheet("border: 1px solid gray; padding: 5px;")
        return widget

    def create_note(self):
        dialog = NoteDialog()
        if dialog.exec_():
            title, content = dialog.get_data()
            if title.strip():
                note = Note(title=title, content=content)
                self.session.add(note)
                self.session.commit()
                self.load_notes()

    def edit_note(self, note):
        dialog = NoteDialog(note.title, note.content)
        if dialog.exec_():
            title, content = dialog.get_data()
            note.title = title
            note.content = content
            self.session.commit()
            self.load_notes()

    def delete_note(self, note):
        confirm = QMessageBox.question(self, "Löschen", "Diese Notiz wirklich löschen?")
        if confirm == QMessageBox.Yes:
            self.session.delete(note)
            self.session.commit()
            self.load_notes()


class NoteDialog(QDialog):
    def __init__(self, title="", content=""):
        super().__init__()
        self.setWindowTitle("Notiz bearbeiten" if title else "Neue Notiz")
        layout = QVBoxLayout()

        self.title_input = QLineEdit(title)
        self.content_input = QTextEdit(content)

        layout.addWidget(QLabel("Titel:"))
        layout.addWidget(self.title_input)
        layout.addWidget(QLabel("Inhalt:"))
        layout.addWidget(self.content_input)

        save_btn = QPushButton("Speichern")
        save_btn.clicked.connect(self.accept)
        layout.addWidget(save_btn)

        self.setLayout(layout)

    def get_data(self):
        return self.title_input.text(), self.content_input.toPlainText()
