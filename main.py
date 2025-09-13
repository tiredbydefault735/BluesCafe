import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QStackedWidget,
    QSystemTrayIcon,
    QLabel,
)
from PyQt5.QtGui import QIcon, QMovie
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtCore import QUrl, Qt
from models.database import Base, engine, Session
from models.column import Columnn
from models.card import Card
from ui.column_widget import ColumnWidget
from ui.deadline_page import DeadlinePage
from ui.notes_page import NotesPage
from ui.statistics_page import StatisticsPage
from settings_manager import load_settings, save_settings

Base.metadata.create_all(engine)


def load_stylesheets(paths):
    combined = ""
    for path in paths:
        with open(path, "r") as f:
            combined += f.read() + "\n"
    return combined


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.rain_label = QLabel(self)
        self.rain_label.setGeometry(0, 0, self.width(), self.height())
        self.rain_label.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.rain_label.setStyleSheet("background: transparent;")

        self.rain_movie = QMovie("assets/rain.gif")
        self.rain_label.setMovie(self.rain_movie)
        self.rain_movie.start()
        self.setWindowTitle("Commission Tracker")
        self.showFullScreen()
        # Regenanimation als Hintergrund

        # Design laden
        self.setStyleSheet(
            load_stylesheets(
                ["styles/base.qss", "styles/theme_dark.qss", "styles/components.qss"]
            )
        )

        self.session = Session()
        self.columns = []

        # Tray-Icon für Benachrichtigungen
        self.tray = QSystemTrayIcon(QIcon("assets/icon.png"), self)
        self.tray.setVisible(True)

        # Musikplayer
        self.music_player = QMediaPlayer()
        self.music_player.setMedia(
            QMediaContent(QUrl.fromLocalFile("assets/music/lofi.mp3"))
        )
        self.music_player.setVolume(30)
        self.music_on = False

        # Einstellungen laden
        self.settings = load_settings()
        self.show_complete = self.settings.get("show_complete", False)
        self.show_cancelled = self.settings.get("show_cancelled", False)

        # Seitencontainer
        self.stack = QStackedWidget()
        self.table_page = QWidget()
        self.deadline_page = DeadlinePage(self.tray)
        self.notes_page = NotesPage()
        self.statistics_page = StatisticsPage()

        self.stack.addWidget(self.table_page)
        self.stack.addWidget(self.deadline_page)
        self.stack.addWidget(self.notes_page)
        self.stack.addWidget(self.statistics_page)

        # Navigation
        nav = QHBoxLayout()
        btn_table = QPushButton("📋 Tabelle")
        btn_deadline = QPushButton("⏰ Deadlines")
        btn_notes = QPushButton("🗒️ Notizen")
        btn_stats = QPushButton("📊 Statistiken")

        toggle_complete_btn = QPushButton("✔️ Complete anzeigen")
        toggle_cancelled_btn = QPushButton("❌ Cancelled anzeigen")
        toggle_complete_btn.setCheckable(True)
        toggle_cancelled_btn.setCheckable(True)
        toggle_complete_btn.setChecked(self.show_complete)
        toggle_cancelled_btn.setChecked(self.show_cancelled)
        toggle_complete_btn.clicked.connect(self.toggle_complete)
        toggle_cancelled_btn.clicked.connect(self.toggle_cancelled)

        music_btn = QPushButton("🎵 Musik")
        music_btn.setCheckable(True)
        music_btn.clicked.connect(self.toggle_music)

        exit_btn = QPushButton("Exit")
        exit_btn.setFixedSize(80, 30)
        exit_btn.clicked.connect(self.close)

        btn_table.clicked.connect(lambda: self.stack.setCurrentWidget(self.table_page))
        btn_deadline.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.deadline_page)
        )
        btn_notes.clicked.connect(lambda: self.stack.setCurrentWidget(self.notes_page))
        btn_stats.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.statistics_page)
        )

        nav.addWidget(btn_table)
        nav.addWidget(btn_deadline)
        nav.addWidget(btn_notes)
        nav.addWidget(btn_stats)
        nav.addWidget(toggle_complete_btn)
        nav.addWidget(toggle_cancelled_btn)
        nav.addWidget(music_btn)
        nav.addStretch()
        nav.addWidget(exit_btn)

        # Hauptlayout
        main_layout = QVBoxLayout()
        main_layout.addLayout(nav)
        main_layout.addWidget(self.stack)
        self.setLayout(main_layout)

        # Startseite: Deadlines
        self.stack.setCurrentWidget(self.deadline_page)

        # Tabelle initialisieren
        self.refresh_table_page()

    def toggle_complete(self):
        self.show_complete = not self.show_complete
        self.settings["show_complete"] = self.show_complete
        self.refresh_table_page()

    def toggle_cancelled(self):
        self.show_cancelled = not self.show_cancelled
        self.settings["show_cancelled"] = self.show_cancelled
        self.refresh_table_page()

    def resizeEvent(self, event):
        # Regenanimation an neue Fenstergröße anpassen
        self.rain_label.setGeometry(0, 0, self.width(), self.height())
        super().resizeEvent(event)

    def toggle_music(self):
        self.music_on = not self.music_on
        if self.music_on:
            self.music_player.play()
        else:
            self.music_player.stop()

    def refresh_table_page(self):
        layout = QHBoxLayout()
        column_data = self.session.query(Columnn).all()
        for col in column_data:
            if col.name == "Complete" and not self.show_complete:
                continue
            if col.name == "Cancelled" and not self.show_cancelled:
                continue

            column_widget = ColumnWidget(col)
            self.columns.append(column_widget)
            layout.addWidget(column_widget)

            cards = self.session.query(Card).filter(Card.column_id == col.id).all()
            for card in cards:
                column_widget.add_card(card)

        self.table_page.setLayout(layout)

    def closeEvent(self, event):
        save_settings(self.settings)
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
