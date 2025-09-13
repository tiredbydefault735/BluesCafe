import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QListWidget, QListWidgetItem
)
from PyQt5.QtCore import Qt

class DragDropColumn(QListWidget):
    def __init__(self, title):
        super().__init__()
        self.setAcceptDrops(True)
        self.setDragEnabled(True)
        self.setSpacing(5)
        self.setStyleSheet("background-color: #f0f0f0; border: 1px solid #ccc;")
        self.setFixedWidth(300)

    def dragEnterEvent(self, event):
        event.accept()

    def dragMoveEvent(self, event):
        event.accept()

    def dropEvent(self, event):
        item = event.source().currentItem()
        if item:
            event.source().takeItem(event.source().row(item))
            self.addItem(item.text())

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Commission Tracker Prototype")
        self.showFullScreen()

        # Exit Button
        exit_btn = QPushButton("Exit")
        exit_btn.setFixedSize(80, 30)
        exit_btn.clicked.connect(self.close)

        # Layouts
        top_bar = QHBoxLayout()
        top_bar.addStretch()
        top_bar.addWidget(exit_btn)

        columns_layout = QHBoxLayout()
        self.column1 = DragDropColumn("To Do")
        self.column2 = DragDropColumn("Done")

        # Testkarte
        test_card = QListWidgetItem("📝 Testkarte: Auftrag #001")
        self.column1.addItem(test_card)

        columns_layout.addWidget(self.column1)
        columns_layout.addWidget(self.column2)

        main_layout = QVBoxLayout()
        main_layout.addLayout(top_bar)
        main_layout.addLayout(columns_layout)

        self.setLayout(main_layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
