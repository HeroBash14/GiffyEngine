from PyQt5.QtWidgets import QApplication, QLabel
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import Qt
import sys

app = QApplication(sys.argv)

label = QLabel()
label.setWindowFlags(
    Qt.FramelessWindowHint |
    Qt.WindowStaysOnTopHint |
    Qt.Tool
)
label.setAttribute(Qt.WA_TranslucentBackground)

# === Load animasi GIF ===
movie = QMovie("assets/evernight.gif")
label.setMovie(movie)
movie.start()

label.adjustSize()

# === Hitung posisi agar berada di bawah layar ===
screen = app.primaryScreen().geometry()
label_width = label.width()
label_height = label.height()

# Posisi horizontal: tengah
x = (0)
# Posisi vertical: bawah (dengan sedikit jarak 20px dari bawah)
y = screen.height() - label_height

label.move(x, y)
label.show()

sys.exit(app.exec_())
