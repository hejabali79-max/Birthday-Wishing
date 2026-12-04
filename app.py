import streamlit as st
import sys
import os
import math
import random

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QStackedWidget, QFrame,
    QScrollArea, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer, QRectF, QPointF
from PyQt5.QtGui import (
    QFont, QColor, QPainter, QLinearGradient, QRadialGradient,
    QPainterPath, QPen, QBrush, QPixmap
)


# ==========================================================
# PERSONAL DETAILS
# ==========================================================

FIANCEE_NAME = "Asad Khan"
NICKNAME = "Hubby"
APP_TITLE = "A Birthday Surprise For Asad ❤️"

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
MEMORY_FOLDER = os.path.join(BASE_FOLDER, "memories")

BG = "#0B1224"
GOLD = "#D9B96F"
TEAL = "#8BBFBA"
PINK = "#E879A8"
WHITE = "#FFF5FA"

BUTTON_STYLE = """
QPushButton {
    background-color: #D9B96F;
    color: #0B1224;
    border: 2px solid #8BBFBA;
    border-radius: 22px;
    padding: 11px 18px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #8BBFBA;
}
QPushButton:pressed {
    background-color: #B99A53;
}
QPushButton:disabled {
    background-color: #526477;
    color: #B8C5D5;
}
"""


def make_label(text, size=14, color=WHITE, bold=False,
               italic=False, alignment=Qt.AlignCenter):
    label = QLabel(text)
    label.setAlignment(alignment)
    label.setWordWrap(True)
    font = QFont("Georgia", size)
    font.setBold(bold)
    font.setItalic(italic)
    label.setFont(font)
    label.setStyleSheet(
        f"color: {color}; background: transparent;"
    )
    return label


def make_button(text, callback, width=300, height=54):
    button = QPushButton(text)
    button.setFixedSize(width, height)
    button.setFont(QFont("Georgia", 11, QFont.Bold))
    button.setCursor(Qt.PointingHandCursor)
    button.setStyleSheet(BUTTON_STYLE)
    button.clicked.connect(callback)
    return button


# ==========================================================
# ANIMATED BACKGROUND
# ==========================================================

class AnimatedBackground(QWidget):

    def __init__(self):
        super().__init__()

        self.particles = []

        for _ in range(45):
            self.particles.append([
                random.random(),
                random.random(),
                random.uniform(1, 3),
                random.uniform(0, 6.28)
            ])

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)

    def animate(self):
        for p in self.particles:
            p[3] += 0.07
            p[1] -= 0.001 * p[2]

            if p[1] < 0:
                p[1] = 1.0
                p[0] = random.random()

        self.update()

    def showEvent(self, event):
        self.timer.start(40)
        super().showEvent(event)

    def hideEvent(self, event):
        self.timer.stop()
        super().hideEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        gradient = QLinearGradient(
            0, 0, self.width(), self.height()
        )
        gradient.setColorAt(0, QColor("#0B1224"))
        gradient.setColorAt(0.5, QColor("#14243D"))
        gradient.setColorAt(1, QColor("#203B4D"))

        painter.fillRect(self.rect(), gradient)

        for x, y, size, phase in self.particles:
            alpha = int(
                90 + 130 * (0.5 + 0.5 * math.sin(phase))
            )
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(217, 185, 111, alpha))
            painter.drawEllipse(
                QPointF(x * self.width(), y * self.height()),
                size, size
            )


class BackgroundPage(QWidget):

    def __init__(self):
        super().__init__()
        self.background = AnimatedBackground()
        self.background.setParent(self)

    def resizeEvent(self, event):
        self.background.setGeometry(self.rect())
        self.background.lower()
        super().resizeEvent(event)


# ==========================================================
# PHASE 1 - WELCOME
# ==========================================================

class WelcomePage(BackgroundPage):

    def __init__(self, next_page):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)

        layout.addWidget(
            make_label("A Little Surprise For You", 29, GOLD, True)
        )
        layout.addWidget(
            make_label("♡  ♡  ♡", 38, PINK)
        )
        layout.addWidget(
            make_label(FIANCEE_NAME, 39, WHITE, True)
        )
        layout.addWidget(
            make_label("To My Dearest Hubby 💗", 20, TEAL, italic=True)
        )
        layout.addSpacing(15)
        layout.addWidget(
            make_button("Open Your Surprise 💝", next_page),
            alignment=Qt.AlignCenter
        )


# ==========================================================
# PHASE 2 - CELEBRATION
# ==========================================================

class CelebrationPage(BackgroundPage):

    def __init__(self, next_page):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(17)

        layout.addWidget(
            make_label("✧ A SPECIAL DAY ✧", 16, GOLD, True)
        )
        layout.addWidget(
            make_label("HAPPY BIRTHDAY", 38, WHITE, True)
        )
        layout.addWidget(
            make_label(FIANCEE_NAME.upper(), 39, GOLD, True)
        )
        layout.addWidget(
            make_label("My Sweet Hubby ♡", 25, PINK, italic=True)
        )
        layout.addWidget(
            make_label("🎂  🎀  🎂", 42)
        )
        layout.addWidget(
            make_label(
                "May your life always be filled with happiness,\n"
                "beautiful dreams, endless smiles and love. 💕",
                15, WHITE
            )
        )
        layout.addWidget(
            make_label("You are my favorite blessing. ❤️", 16, GOLD, True)
        )
        layout.addSpacing(10)
        layout.addWidget(
            make_button(
                "Continue To Your Birthday Cake ➜",
                next_page, 340
            ),
            alignment=Qt.AlignCenter
        )


# ==========================================================
# PHASE 3 - ANIMATED CAKE
# ==========================================================

class BirthdayCake(QWidget):

    def __init__(self):
        super().__init__()
        self.setMinimumHeight(300)
        self.time = 0
        self.flames_on = True
        self.wish_started = False
        self.extinguish = 0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)

    def showEvent(self, event):
        self.timer.start(45)
        super().showEvent(event)

    def hideEvent(self, event):
        self.timer.stop()
        super().hideEvent(event)

    def animate(self):
        self.time += 0.15

        if self.wish_started and self.flames_on:
            self.extinguish += 2
            if self.extinguish >= 100:
                self.extinguish = 100
                self.flames_on = False

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        cx = self.width() / 2
        top = self.height() * 0.42
        cake_w = min(self.width() * 0.68, 440)
        cake_h = 105
        left = cx - cake_w / 2

        # Cake shadow
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(0, 0, 0, 65))
        painter.drawEllipse(
            QRectF(left - 10, top + cake_h - 2, cake_w + 20, 24)
        )

        # Cake body
        body = QLinearGradient(left, top, left + cake_w, top + cake_h)
        body.setColorAt(0, QColor("#FFF5FA"))
        body.setColorAt(0.5, QColor("#F5A9C8"))
        body.setColorAt(1, QColor("#C95B8C"))

        painter.setPen(QPen(QColor("#F3C5D8"), 2))
        painter.setBrush(body)
        painter.drawRoundedRect(
            QRectF(left, top, cake_w, cake_h), 17, 17
        )

        # Cake top
        painter.setBrush(QColor("#FFF8FC"))
        painter.drawEllipse(
            QRectF(left, top - 17, cake_w, 40)
        )

        # Icing drips
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#FFF8FC"))

        for i in range(9):
            x = left + 18 + i * (cake_w - 36) / 8
            height = 17 + (i % 3) * 7
            painter.drawRoundedRect(
                QRectF(x - 7, top - 3, 14, height),
                6, 6
            )

        # Strawberries
        for i in range(5):
            x = left + 35 + i * (cake_w - 70) / 4
            painter.setBrush(QColor("#E95C87"))
            painter.drawEllipse(QRectF(x - 8, top + 72, 16, 19))
            painter.setBrush(QColor("#6EAB83"))
            painter.drawEllipse(QRectF(x - 5, top + 67, 10, 8))

        # Heart decoration
        heart = QPainterPath()
        heart.moveTo(cx, top + 55)
        heart.cubicTo(cx - 25, top + 30, cx - 30, top + 75,
                      cx, top + 90)
        heart.cubicTo(cx + 30, top + 75, cx + 25, top + 30,
                      cx, top + 55)

        painter.setBrush(QColor("#C94F83"))
        painter.setPen(QPen(Qt.white, 1))
        painter.drawPath(heart)

        # Candles
        for i, candle_x in enumerate([cx - 65, cx, cx + 65]):
            candle_y = top - 70

            painter.setPen(QPen(QColor("#E9C2D2"), 1))
            painter.setBrush(QColor("#FFF1F7"))
            painter.drawRoundedRect(
                QRectF(candle_x - 7, candle_y, 14, 53), 4, 4
            )

            painter.setPen(QPen(QColor("#59414B"), 2))
            painter.drawLine(
                QPointF(candle_x, candle_y),
                QPointF(candle_x, candle_y - 9)
            )

            if self.flames_on:
                flicker = math.sin(self.time * 5 + i) * 3
                height = (22 + flicker) * (
                    1 - self.extinguish / 100
                )

                if height > 1:
                    flame = QPainterPath()
                    flame.moveTo(candle_x, candle_y - 8)
                    flame.cubicTo(
                        candle_x - 16, candle_y - 24 - height,
                        candle_x + 16, candle_y - 34 - height,
                        candle_x, candle_y - 8 - height
                    )
                    flame.cubicTo(
                        candle_x - 4, candle_y - 15,
                        candle_x + 4, candle_y - 15,
                        candle_x, candle_y - 8
                    )

                    fg = QLinearGradient(
                        candle_x, candle_y - 35,
                        candle_x, candle_y - 5
                    )
                    fg.setColorAt(0, QColor("#FFCB55"))
                    fg.setColorAt(0.5, QColor("#FF8845"))
                    fg.setColorAt(1, QColor("#FFF2A0"))

                    painter.setPen(Qt.NoPen)
                    painter.setBrush(fg)
                    painter.drawPath(flame)


class CakePage(BackgroundPage):

    def __init__(self, next_page):
        super().__init__()
        self.wish_done = False

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(10)

        layout.addWidget(
            make_label("A Cake Made With Love", 28, GOLD, True)
        )
        layout.addWidget(
            make_label("Three candles, a thousand wishes... 💗", 15, TEAL)
        )

        self.cake = BirthdayCake()
        self.cake.setMaximumHeight(370)
        layout.addWidget(self.cake)

        self.instruction = make_label(
            "Close your eyes, make a wish and click below!", 14
        )
        layout.addWidget(self.instruction)

        self.wish_button = make_button(
            "Make a Wish, Hubby! 💗", self.make_wish, 290
        )
        layout.addWidget(self.wish_button, alignment=Qt.AlignCenter)

        self.final_message = make_label("", 14, GOLD, True)
        self.final_message.hide()
        layout.addWidget(self.final_message)

        self.continue_button = make_button(
            "Continue To Your Love Letter 💌", next_page, 340
        )
        self.continue_button.hide()
        layout.addWidget(self.continue_button, alignment=Qt.AlignCenter)

    def make_wish(self):
        if self.wish_done:
            return

        self.wish_done = True
        self.wish_button.setEnabled(False)
        self.cake.wish_started = True
        self.instruction.setText("Your beautiful wish is on its way... ✨")
        QTimer.singleShot(3000, self.show_wish_message)

    def show_wish_message(self):
        self.final_message.setText(
            "All your candles are out! ✨\n\n"
            "May every wish in your heart come true.\n"
            "May your smile never fade.\n"
            "I love you, my Hubby! ❤️"
        )
        self.final_message.show()
        self.continue_button.show()
        self.instruction.setText("Your birthday wish is complete! 💕")


# ==========================================================
# PHASE 4 - LOVE LETTER
# ==========================================================

class LoveLetterPage(BackgroundPage):

    def __init__(self, next_page):
        super().__init__()

        self.letter_text = (
            f"My Dearest {FIANCEE_NAME}, My Sweet {NICKNAME}, ❤️\n\n"
            "I don't know where to begin, because sometimes my heart "
            "has so many feelings that words cannot explain them.\n\n"
            "You are not just someone special in my life. You are the "
            "person who makes ordinary moments feel beautiful. Your "
            "happiness matters to me, your smile means more than you know, "
            "and the thought of you can make my hardest days brighter.\n\n"
            "I want us to laugh over silly things, share secrets, celebrate "
            "tiny victories, support each other on difficult days and "
            "create memories that we will smile about years later.\n\n"
            "I cannot promise that every day will be perfect. But I can "
            "promise that I will always value our bond and do my best "
            "to fill our journey with kindness, respect, patience and love.\n\n"
            "Happy Birthday once again, my precious Hubby! May life give "
            "you every happiness your heart deserves. May your dreams "
            "find their way to reality, and may you always have reasons "
            "to smile.\n\n"
            "With all my love,\nForever Yours, ❤️\nYour Life... 💕"
        )

        self.index = 0

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 20, 25, 20)
        layout.setSpacing(12)

        layout.addWidget(
            make_label("A Letter From My Heart", 28, GOLD, True)
        )
        layout.addWidget(
            make_label("Some feelings are too beautiful to stay unspoken...", 13, TEAL)
        )

        self.open_button = make_button(
            "Open My Letter 💌", self.open_letter, 250
        )
        layout.addWidget(self.open_button, alignment=Qt.AlignCenter)

        self.letter_box = QFrame()
        self.letter_box.setStyleSheet("""
            QFrame {
                background: rgba(255,255,255,235);
                border: 2px solid #D9B96F;
                border-radius: 18px;
            }
        """)

        box_layout = QVBoxLayout(self.letter_box)

        self.letter_label = QLabel("")
        self.letter_label.setWordWrap(True)
        self.letter_label.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.letter_label.setFont(QFont("Georgia", 12))
        self.letter_label.setStyleSheet(
            "color: #75445A; background: transparent; padding: 10px;"
        )

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.letter_label)
        scroll.setStyleSheet("QScrollArea { border: none; }")
        box_layout.addWidget(scroll)

        self.letter_box.hide()
        layout.addWidget(self.letter_box, 1)

        self.status = make_label("", 12, TEAL, italic=True)
        layout.addWidget(self.status)

        self.continue_button = make_button(
            "Continue To Our Memories 📸", next_page, 330
        )
        self.continue_button.hide()
        layout.addWidget(self.continue_button, alignment=Qt.AlignCenter)

        self.typing_timer = QTimer(self)
        self.typing_timer.timeout.connect(self.type_letter)

    def open_letter(self):
        self.open_button.hide()
        self.letter_box.show()
        self.status.setText("Writing your letter... 💗")
        self.typing_timer.start(18)

    def type_letter(self):
        if self.index < len(self.letter_text):
            self.index = min(
                self.index + 3, len(self.letter_text)
            )
            self.letter_label.setText(self.letter_text[:self.index])
        else:
            self.typing_timer.stop()
            self.status.setText("Letter delivered with endless love! 💌")
            self.continue_button.show()


# ==========================================================
# PHASE 5 - MEMORIES GALLERY
# ==========================================================

class MemoriesPage(BackgroundPage):

    def __init__(self, next_page):
        super().__init__()

        self.photos = []
        self.index = 0
        self.playing = True

        if os.path.isdir(MEMORY_FOLDER):
            for filename in sorted(os.listdir(MEMORY_FOLDER), key=str.lower):
                if filename.lower().endswith(
                    (".jpg", ".jpeg", ".png", ".bmp", ".webp")
                ):
                    path = os.path.join(MEMORY_FOLDER, filename)
                    pixmap = QPixmap(path)
                    if not pixmap.isNull():
                        self.photos.append(path)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 12, 20, 12)
        layout.setSpacing(9)

        layout.addWidget(
            make_label("Our Beautiful Memories", 28, GOLD, True)
        )
        layout.addWidget(
            make_label(
                "Every picture holds a little piece of my heart. ❤️",
                13, TEAL
            )
        )

        self.photo_label = QLabel()
        self.photo_label.setMinimumSize(300, 260)
        self.photo_label.setMaximumSize(650, 390)
        self.photo_label.setAlignment(Qt.AlignCenter)
        self.photo_label.setStyleSheet("""
            QLabel {
                background: rgba(255,255,255,235);
                border: 3px solid #D9B96F;
                border-radius: 18px;
                color: #75445A;
                padding: 8px;
            }
        """)
        layout.addWidget(self.photo_label, alignment=Qt.AlignCenter)

        self.caption = make_label("", 14, GOLD, italic=True)
        layout.addWidget(self.caption)

        self.counter = make_label("", 11, TEAL)
        layout.addWidget(self.counter)

        buttons = QHBoxLayout()

        self.previous_button = make_button(
            "❮ Previous", self.previous_photo, 125, 45
        )
        self.play_button = make_button(
            "⏸ Pause", self.toggle_slideshow, 125, 45
        )
        self.next_button = make_button(
            "Next ❯", self.next_photo, 125, 45
        )

        buttons.addWidget(self.previous_button)
        buttons.addWidget(self.play_button)
        buttons.addWidget(self.next_button)
        layout.addLayout(buttons)

        layout.addWidget(
            make_button(
                "Continue To 50 Reasons I Love You 💕",
                next_page, 370
            ),
            alignment=Qt.AlignCenter
        )

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_photo)

        if self.photos:
            self.show_photo()
            self.timer.start(3500)
        else:
            self.photo_label.setText(
                "No Memories Found! 💗\n\n"
                "Add JPG or PNG pictures inside your memories folder."
            )
            self.caption.setText("Our memories are waiting for you...")
            self.counter.setText("0 Photos Found")
            self.previous_button.setEnabled(False)
            self.next_button.setEnabled(False)
            self.play_button.setEnabled(False)

    def showEvent(self, event):
        if self.photos and self.playing:
            self.timer.start(3500)
        super().showEvent(event)

    def hideEvent(self, event):
        self.timer.stop()
        super().hideEvent(event)

    def show_photo(self):
        if not self.photos:
            return

        pixmap = QPixmap(self.photos[self.index])
        scaled = pixmap.scaled(
            self.photo_label.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.photo_label.setPixmap(scaled)

        captions = [
            "A moment I wish I could relive. ❤️",
            "One picture, a thousand feelings. 💗",
            "My favorite memories have you in them. 🥹",
            "Every little moment is special with you. 🌸",
            "A beautiful memory, forever in my heart. 💕"
        ]

        self.caption.setText(
            captions[self.index % len(captions)]
        )
        self.counter.setText(
            f"Memory {self.index + 1} of {len(self.photos)}"
        )

    def next_photo(self):
        if not self.photos:
            return
        self.index = (self.index + 1) % len(self.photos)
        self.show_photo()

    def previous_photo(self):
        if not self.photos:
            return
        self.index = (self.index - 1) % len(self.photos)
        self.show_photo()

    def toggle_slideshow(self):
        if self.playing:
            self.timer.stop()
            self.playing = False
            self.play_button.setText("▶ Play")
        else:
            self.playing = True
            self.play_button.setText("⏸ Pause")
            if self.isVisible():
                self.timer.start(3500)

    def resizeEvent(self, event):
        if self.photos:
            self.show_photo()
        super().resizeEvent(event)


# ==========================================================
# PHASE 6 - 50 LOVE NOTES
# ==========================================================

LOVE_NOTES = [
    "Your smile can turn an ordinary day into my favorite day. ❤️",
    "I love the way you make my heart feel at home.",
    "You are my favorite person to laugh with.",
    "Even the smallest moments feel special when they include you.",
    "I am grateful that our paths crossed.",
    "Your happiness will always matter to me.",
    "I love hearing about your dreams and plans.",
    "You make my world a little brighter just by being in it.",
    "I want to keep making beautiful memories with you.",
    "You are the sweetest part of so many of my thoughts.",
    "I love your playful side and the way you make me smile.",
    "You deserve kindness, peace, and every beautiful thing.",
    "I will always cheer for your goals.",
    "You make distance feel smaller and love feel stronger.",
    "I love the little things that make you uniquely you.",
    "Your voice is one of my favorite sounds.",
    "I want to celebrate your wins, big and small.",
    "You remind me that love can be gentle and joyful.",
    "I hope I never stop finding new reasons to admire you.",
    "You are worth every effort it takes to make you smile.",
    "I love sharing silly jokes and quiet moments with you.",
    "You make my heart do its happiest little dance.",
    "I want to be someone you can always count on.",
    "Your dreams deserve a thousand chances.",
    "I love how one message from you can change my mood.",
    "You are a beautiful chapter in my life.",
    "I want to learn, grow, and become better alongside you.",
    "You make even simple conversations memorable.",
    "I admire the person you are and the person you are becoming.",
    "I choose to appreciate you, not just today but every day.",
    "I hope life gives you countless reasons to laugh.",
    "You are my favorite notification. 💗",
    "I love the thought of all the memories still waiting for us.",
    "Your kindness is one of the things I treasure most.",
    "I want to hold your hand through every season of life.",
    "You make my heart feel understood.",
    "I love that I can be playful and sincere with you.",
    "I will never take the joy you bring for granted.",
    "You deserve a love that feels safe, honest, and patient.",
    "I am proud of you, even for the battles nobody sees.",
    "You make the future feel full of possibility.",
    "I want to keep discovering the world with you.",
    "You are loved more than this little note can explain.",
    "I would still pick your smile in a room full of sunshine.",
    "Thank you for being part of my story.",
    "I love your hopes, your ideas, and your beautiful heart.",
    "No matter how busy life gets, you are important to me.",
    "I want our love to keep growing through care and respect.",
    "You are my favorite reason to believe in beautiful tomorrows.",
    "And my biggest reason: you are simply you. I love you, Hubby. ❤️"
]


class LoveJarWidget(QWidget):

    def __init__(self):
        super().__init__()
        self.setMinimumSize(210, 190)
        self.phase = 0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)

    def showEvent(self, event):
        self.timer.start(45)
        super().showEvent(event)

    def hideEvent(self, event):
        self.timer.stop()
        super().hideEvent(event)

    def animate(self):
        self.phase += 0.08
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        cx = self.width() / 2
        cy = self.height() / 2 + 5
        jar_w = min(175, self.width() * 0.72)
        jar_h = min(155, self.height() * 0.72)
        left = cx - jar_w / 2
        top = cy - jar_h / 2

        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(0, 0, 0, 55))
        painter.drawEllipse(
            QRectF(left - 7, top + jar_h - 1, jar_w + 14, 18)
        )

        glass = QLinearGradient(left, top, left + jar_w, top + jar_h)
        glass.setColorAt(0, QColor(255, 255, 255, 220))
        glass.setColorAt(0.5, QColor(255, 235, 245, 180))
        glass.setColorAt(1, QColor(238, 175, 205, 180))

        painter.setBrush(QBrush(glass))
        painter.setPen(QPen(QColor("#D9B96F"), 3))
        painter.drawRoundedRect(
            QRectF(left, top + 15, jar_w, jar_h - 15), 25, 25
        )

        colors = ["#E879A8", "#F4B6CE", "#FFFFFF", "#D96898"]
        for i in range(12):
            x = left + 20 + (i * 31 % max(1, int(jar_w - 38)))
            y = top + 45 + (i * 23 % max(1, int(jar_h - 65)))

            painter.save()
            painter.translate(
                x, y + math.sin(self.phase + i) * 2
            )
            painter.rotate((i * 17) % 30 - 15)
            painter.setPen(QPen(QColor("#D77C9F"), 1))
            painter.setBrush(QColor(colors[i % len(colors)]))
            painter.drawRoundedRect(
                QRectF(-10, -7, 21, 15), 3, 3
            )
            painter.restore()

        painter.setPen(QPen(QColor("#D9B96F"), 2))
        painter.setBrush(QColor("#F7C7DA"))
        painter.drawRoundedRect(
            QRectF(cx - jar_w * 0.28, top, jar_w * 0.56, 23), 6, 6
        )
        painter.setBrush(QColor("#D9B96F"))
        painter.drawRoundedRect(
            QRectF(cx - jar_w * 0.31, top - 7, jar_w * 0.62, 13), 5, 5
        )


class LoveJarPage(BackgroundPage):

    def __init__(self, next_page):
        super().__init__()

        self.revealed = []
        self.remaining = list(range(len(LOVE_NOTES)))
        random.shuffle(self.remaining)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(8)

        layout.addWidget(
            make_label("A Jar Full of Love", 28, GOLD, True)
        )
        layout.addWidget(
            make_label(
                "50 little reminders of how special you are, Hubby. 💗",
                13, TEAL
            )
        )

        self.jar = LoveJarWidget()
        self.jar.setMaximumHeight(200)
        layout.addWidget(self.jar, alignment=Qt.AlignCenter)

        self.counter = make_label("0 of 50 love notes opened", 12, GOLD, True)
        layout.addWidget(self.counter)

        self.note_card = QFrame()
        self.note_card.setMinimumHeight(95)
        self.note_card.setMaximumWidth(650)
        self.note_card.setStyleSheet("""
            QFrame {
                background: rgba(255,255,255,235);
                border: 2px solid #D9B96F;
                border-radius: 18px;
            }
        """)

        card_layout = QVBoxLayout(self.note_card)

        self.note_number = make_label(
            "A little note, just for you...", 11, "#C45A89", True
        )
        self.note_text = make_label(
            "Every folded note holds a little piece of my heart. ❤️",
            14, "#75445A", italic=True
        )

        card_layout.addWidget(self.note_number)
        card_layout.addWidget(self.note_text)

        layout.addWidget(self.note_card, alignment=Qt.AlignCenter)

        self.reveal_button = make_button(
            "Pick a Love Note 💌", self.reveal_note, 270
        )
        layout.addWidget(self.reveal_button, alignment=Qt.AlignCenter)

        self.finish_message = make_label("", 12, GOLD, True)
        self.finish_message.hide()
        layout.addWidget(self.finish_message)

        layout.addWidget(
            make_button(
                "Open Your Final Surprise 💖",
                next_page, 310
            ),
            alignment=Qt.AlignCenter
        )

    def reveal_note(self):
        if not self.remaining:
            return

        note_index = self.remaining.pop()
        self.revealed.append(note_index)
        number = len(self.revealed)

        self.note_number.setText(f"LOVE NOTE {number:02d} / 50 ✨")
        self.note_text.setText(LOVE_NOTES[note_index])
        self.counter.setText(f"{number} of 50 love notes opened")

        if not self.remaining:
            self.reveal_button.setEnabled(False)
            self.reveal_button.setText("All 50 Notes Revealed 💗")
            self.finish_message.setText(
                "You opened every little note! ❤️\n"
                "I would fill a thousand more with reasons to make you smile."
            )
            self.finish_message.show()

    def reset_notes(self):
        self.revealed.clear()
        self.remaining = list(range(len(LOVE_NOTES)))
        random.shuffle(self.remaining)
        self.counter.setText("0 of 50 love notes opened")
        self.note_number.setText("A little note, just for you...")
        self.note_text.setText(
            "Every folded note holds a little piece of my heart. ❤️"
        )
        self.reveal_button.setEnabled(True)
        self.reveal_button.setText("Pick a Love Note 💌")
        self.finish_message.hide()


# ==========================================================
# PHASE 7 - FINAL HEART ANIMATION
# ==========================================================

class FinalHeartAnimation(QWidget):

    def __init__(self):
        super().__init__()
        self.setMinimumHeight(190)
        self.pulse = 0
        self.particles = [
            [
                random.random(),
                random.random(),
                random.uniform(1, 3),
                random.random() * 6.28
            ]
            for _ in range(35)
        ]

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)

    def showEvent(self, event):
        self.timer.start(35)
        super().showEvent(event)

    def hideEvent(self, event):
        self.timer.stop()
        super().hideEvent(event)

    def animate(self):
        self.pulse += 0.075
        for p in self.particles:
            p[3] += 0.05
            p[1] -= 0.002
            if p[1] < 0:
                p[1] = 1
                p[0] = random.random()
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w, h = self.width(), self.height()

        for x, y, size, phase in self.particles:
            alpha = int(
                90 + 120 * (0.5 + 0.5 * math.sin(phase))
            )
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(255, 170, 205, alpha))
            painter.drawEllipse(
                QPointF(x * w, y * h), size, size
            )

        scale = 1 + 0.055 * math.sin(self.pulse)
        heart_w = 105 * scale
        heart_h = 95 * scale
        cx, cy = w / 2, h / 2

        path = QPainterPath()
        path.moveTo(cx, cy + heart_h * 0.42)
        path.cubicTo(
            cx - heart_w * 0.95, cy - heart_h * 0.10,
            cx - heart_w * 0.55, cy - heart_h * 0.82,
            cx, cy - heart_h * 0.30
        )
        path.cubicTo(
            cx + heart_w * 0.55, cy - heart_h * 0.82,
            cx + heart_w * 0.95, cy - heart_h * 0.10,
            cx, cy + heart_h * 0.42
        )

        gradient = QLinearGradient(
            cx - heart_w, cy - heart_h,
            cx + heart_w, cy + heart_h
        )
        gradient.setColorAt(0, QColor("#FFB6D2"))
        gradient.setColorAt(0.55, QColor("#F06B9F"))
        gradient.setColorAt(1, QColor("#C94F83"))

        painter.setPen(QPen(QColor("#FFF0F6"), 2))
        painter.setBrush(QBrush(gradient))
        painter.drawPath(path)


class FinalSurprisePage(BackgroundPage):

    def __init__(self, replay_callback, next_page):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(25, 12, 25, 12)
        layout.setSpacing(9)

        layout.addWidget(
            make_label("ONE LAST THING, MY LOVE", 12, GOLD, True)
        )
        layout.addWidget(
            make_label("For You, My Hubby 💗", 29, WHITE, True)
        )
        layout.addWidget(
            make_label(
                "A little ending to this surprise, and a reminder "
                "that my love has no ending.",
                12, TEAL, italic=True
            )
        )

        self.heart = FinalHeartAnimation()
        self.heart.setMaximumWidth(500)
        layout.addWidget(self.heart, alignment=Qt.AlignCenter)

        self.full_message = (
            f"Dear {NICKNAME},\n\n"
            f"{FIANCEE_NAME}, you make ordinary moments feel special. "
            "I hope this little birthday surprise reminds you how deeply "
            "you are cherished. May your days be filled with peace, "
            "laughter, beautiful dreams, and every happiness your heart "
            "can hold.\n\n"
            "No matter how many birthdays come and go, I will always "
            "wish for your smile to stay bright. Happy Birthday, my love.\n\n"
            "Forever sending you love,\nYour Love 💗"
        )

        self.char_index = 0
        self.message = make_label("", 13, GOLD, italic=True)
        self.message.setMinimumHeight(115)
        self.message.setMaximumWidth(750)
        self.message.setStyleSheet("""
            QLabel {
                color: #F0E2BD;
                background: rgba(11,18,36,180);
                border: 2px solid #D9B96F;
                border-radius: 18px;
                padding: 14px;
            }
        """)
        layout.addWidget(self.message, alignment=Qt.AlignCenter)

        self.typing_timer = QTimer(self)
        self.typing_timer.timeout.connect(self.type_next_character)

        layout.addWidget(
            make_button(
                "Enter Our Universe ✨", next_page, 300
            ),
            alignment=Qt.AlignCenter
        )

        layout.addWidget(
            make_button(
                "Replay Our Birthday Surprise ↺",
                replay_callback, 300
            ),
            alignment=Qt.AlignCenter
        )

    def showEvent(self, event):
        self.start_typing()
        super().showEvent(event)

    def hideEvent(self, event):
        self.typing_timer.stop()
        super().hideEvent(event)

    def start_typing(self):
        self.char_index = 0
        self.message.clear()
        self.typing_timer.start(24)

    def type_next_character(self):
        if self.char_index >= len(self.full_message):
            self.typing_timer.stop()
            return

        self.char_index += 1
        self.message.setText(
            self.full_message[:self.char_index]
        )


# ==========================================================
# PHASE 8 - THE UNIVERSE OF US
# ==========================================================

class UniverseAnimation(QWidget):
    """Galaxy, merging stars, blooming golden rose and floating memories."""

    def __init__(self):
        super().__init__()
        self.setMinimumHeight(330)

        self.progress = 0.0
        self.angle = 0.0
        self.twinkle = 0.0

        self.stars = [
            [
                random.random(),
                random.random(),
                random.uniform(1, 3),
                random.random() * 6.28
            ]
            for _ in range(100)
        ]

        self.memory_pixmaps = []

        if os.path.isdir(MEMORY_FOLDER):
            for filename in sorted(os.listdir(MEMORY_FOLDER)):
                if filename.lower().endswith(
                    (".jpg", ".jpeg", ".png", ".bmp", ".webp")
                ):
                    pixmap = QPixmap(
                        os.path.join(MEMORY_FOLDER, filename)
                    )
                    if not pixmap.isNull():
                        self.memory_pixmaps.append(pixmap)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)

    def showEvent(self, event):
        self.progress = 0
        self.angle = 0
        self.timer.start(35)
        super().showEvent(event)

    def hideEvent(self, event):
        self.timer.stop()
        super().hideEvent(event)

    def animate(self):
        self.progress = min(1.0, self.progress + 0.0035)
        self.angle += 0.012
        self.twinkle += 0.08

        for star in self.stars:
            star[3] += 0.06

        self.update()

    def draw_star(self, painter, x, y, radius, color):
        painter.save()
        painter.setPen(Qt.NoPen)
        painter.setBrush(color)
        painter.drawEllipse(QPointF(x, y), radius, radius)
        painter.setPen(QPen(color, 1.5))
        painter.drawLine(
            QPointF(x - radius * 2.2, y),
            QPointF(x + radius * 2.2, y)
        )
        painter.drawLine(
            QPointF(x, y - radius * 2.2),
            QPointF(x, y + radius * 2.2)
        )
        painter.restore()

    def draw_rose(self, painter, cx, cy):
        bloom = max(
            0.0,
            min(1.0, (self.progress - 0.48) / 0.30)
        )

        if bloom <= 0:
            return

        painter.save()
        painter.translate(cx, cy + 15)

        # Stem
        painter.setPen(QPen(QColor("#79A88B"), 5))
        painter.drawLine(QPointF(0, 18), QPointF(0, 78))

        # Leaves
        painter.setPen(QPen(QColor("#6EAB83"), 2))
        painter.setBrush(QColor("#6EAB83"))

        leaf = QPainterPath()
        leaf.moveTo(0, 48)
        leaf.cubicTo(-35, 22, -48, 47, 0, 61)
        painter.drawPath(leaf)

        leaf2 = QPainterPath()
        leaf2.moveTo(0, 58)
        leaf2.cubicTo(35, 30, 48, 54, 0, 70)
        painter.drawPath(leaf2)

        # Petals grow gradually
        painter.scale(
            0.25 + bloom * 0.75,
            0.25 + bloom * 0.75
        )

        for i in range(10):
            painter.save()
            painter.rotate(
                i * 36 + math.sin(self.angle) * 2
            )

            petal_gradient = QLinearGradient(
                -15, -12, 15, 15
            )
            petal_gradient.setColorAt(0, QColor("#FFF0B5"))
            petal_gradient.setColorAt(0.5, QColor("#D9B96F"))
            petal_gradient.setColorAt(1, QColor("#A77A36"))

            painter.setPen(QPen(QColor("#F4D995"), 1))
            painter.setBrush(QBrush(petal_gradient))
            painter.drawEllipse(
                QRectF(-12, -43, 24, 52)
            )
            painter.restore()

        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#FFE6A0"))
        painter.drawEllipse(QRectF(-10, -10, 20, 20))
        painter.restore()

    def draw_memories(self, painter, cx, cy):
        if not self.memory_pixmaps or self.progress < 0.65:
            return

        reveal = min(
            1.0, (self.progress - 0.65) / 0.25
        )

        count = min(4, len(self.memory_pixmaps))
        orbit_radius = 145

        for i in range(count):
            angle = (
                self.angle * 0.7 + (2 * math.pi * i / count)
            )

            x = cx + math.cos(angle) * orbit_radius * reveal
            y = cy + 80 + math.sin(angle) * 45 * reveal

            pixmap = self.memory_pixmaps[i].scaled(
                76, 76,
                Qt.KeepAspectRatioByExpanding,
                Qt.SmoothTransformation
            )

            painter.save()
            painter.translate(x, y)
            painter.rotate(math.sin(angle) * 8)

            painter.setPen(QPen(QColor("#D9B96F"), 3))
            painter.setBrush(QColor(11, 18, 36, 230))
            painter.drawRoundedRect(
                QRectF(-43, -43, 86, 86), 9, 9
            )

            painter.setClipRect(QRectF(-37, -37, 74, 74))
            painter.drawPixmap(
                QRectF(-37, -37, 74, 74),
                pixmap,
                QRectF(pixmap.rect())
            )

            painter.restore()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w, h = self.width(), self.height()
        cx = w / 2
        cy = h * 0.40

        # Galaxy glow
        glow = QRadialGradient(
            QPointF(cx, cy), min(w, h) * 0.48
        )
        glow.setColorAt(0, QColor(45, 82, 110, 100))
        glow.setColorAt(0.55, QColor(26, 49, 76, 55))
        glow.setColorAt(1, QColor(11, 18, 36, 0))

        painter.fillRect(self.rect(), QBrush(glow))

        # Background stars
        for x, y, size, phase in self.stars:
            alpha = int(
                90 + 140 * (
                    0.5 + 0.5 * math.sin(phase + self.twinkle)
                )
            )
            self.draw_star(
                painter,
                x * w, y * h, size,
                QColor(255, 225, 160, alpha)
            )

        # Two stars move together
        distance = w * 0.34 * (1 - self.progress)
        left_x = cx - distance
        right_x = cx + distance
        star_y = cy - 5

        self.draw_star(
            painter, left_x, star_y, 8, QColor("#FFE5A0")
        )
        self.draw_star(
            painter, right_x, star_y, 8, QColor("#D9B96F")
        )

        if self.progress > 0.65:
            painter.setPen(
                QPen(
                    QColor(217, 185, 111, 210), 3
                )
            )
            painter.drawLine(
                QPointF(cx - 35, star_y),
                QPointF(cx + 35, star_y)
            )

        if self.progress >= 0.95:
            pulse = 1 + 0.2 * math.sin(self.angle * 2)
            self.draw_star(
                painter, cx, star_y, 13 * pulse,
                QColor("#FFF0B5")
            )

        self.draw_rose(painter, cx, cy + 55)
        self.draw_memories(painter, cx, cy)

        if self.progress >= 1:
            painter.setPen(Qt.NoPen)
            painter.setBrush(
                QColor(
                    217, 185, 111,
                    int(35 + 25 * math.sin(self.angle * 2))
                )
            )
            painter.drawEllipse(
                QPointF(cx, cy - 5), 42, 42
            )


class UniversePage(BackgroundPage):

    def __init__(self, replay_callback):
        super().__init__()

        self.elapsed_seconds = 0

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setContentsMargins(22, 10, 22, 10)
        layout.setSpacing(7)

        layout.addWidget(
            make_label("✦ OUR OWN LITTLE UNIVERSE ✦", 12, GOLD, True)
        )
        layout.addWidget(
            make_label("The Universe of Us", 30, GOLD, True)
        )
        layout.addWidget(
            make_label(
                "Two stars, one beautiful story, and a thousand memories.",
                12, TEAL, italic=True
            )
        )

        self.universe = UniverseAnimation()
        self.universe.setMaximumHeight(370)
        layout.addWidget(self.universe)

        self.message = make_label(
            "In every universe, in every lifetime,\n"
            "may kindness, laughter and love always find us.\n\n"
            "You are one of my most beautiful blessings,\n"
            "and I hope your future shines as brightly as the stars.\n\n"
            "Happy Birthday, Asad Khan. ❤️",
            13, GOLD, italic=True
        )
        self.message.setStyleSheet("""
            QLabel {
                color: #F0E2BD;
                background: rgba(11,18,36,175);
                border: 2px solid #D9B96F;
                border-radius: 18px;
                padding: 12px;
            }
        """)
        layout.addWidget(self.message)

        self.timer_label = make_label(
            "Our little celebration: 00:00:00", 11, TEAL
        )
        layout.addWidget(self.timer_label)

        layout.addWidget(
            make_button(
                "Replay Our Beautiful Story ↺",
                replay_callback, 310
            ),
            alignment=Qt.AlignCenter
        )

        self.clock = QTimer(self)
        self.clock.timeout.connect(self.update_clock)

    def showEvent(self, event):
        self.elapsed_seconds = 0
        self.timer_label.setText(
            "Our little celebration: 00:00:00"
        )
        self.clock.start(1000)
        super().showEvent(event)

    def hideEvent(self, event):
        self.clock.stop()
        super().hideEvent(event)

    def update_clock(self):
        self.elapsed_seconds += 1

        hours, remainder = divmod(self.elapsed_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        self.timer_label.setText(
            f"Our little celebration: "
            f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        )


# ==========================================================
# MAIN APPLICATION - ALL 8 PHASES
# ==========================================================

class BirthdaySurprise(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(APP_TITLE)
        self.setMinimumSize(750, 600)
        self.resize(950, 750)

        self.pages = QStackedWidget()
        self.setCentralWidget(self.pages)

        self.welcome_page = WelcomePage(
            lambda: self.pages.setCurrentIndex(1)
        )

        self.celebration_page = CelebrationPage(
            lambda: self.pages.setCurrentIndex(2)
        )

        self.cake_page = CakePage(
            lambda: self.pages.setCurrentIndex(3)
        )

        self.love_letter_page = LoveLetterPage(
            lambda: self.pages.setCurrentIndex(4)
        )

        self.memories_page = MemoriesPage(
            lambda: self.pages.setCurrentIndex(5)
        )

        self.love_jar_page = LoveJarPage(
            lambda: self.pages.setCurrentIndex(6)
        )

        self.final_surprise_page = FinalSurprisePage(
            self.restart_surprise,
            lambda: self.pages.setCurrentIndex(7)
        )

        self.universe_page = UniversePage(
            self.restart_surprise
        )

        self.pages.addWidget(self.welcome_page)          # 0
        self.pages.addWidget(self.celebration_page)      # 1
        self.pages.addWidget(self.cake_page)             # 2
        self.pages.addWidget(self.love_letter_page)      # 3
        self.pages.addWidget(self.memories_page)         # 4
        self.pages.addWidget(self.love_jar_page)         # 5
        self.pages.addWidget(self.final_surprise_page)   # 6
        self.pages.addWidget(self.universe_page)         # 7

        self.pages.setCurrentIndex(0)

    def restart_surprise(self):
        self.love_jar_page.reset_notes()

        # Reset cake wish for replay
        self.cake_page.wish_done = False
        self.cake_page.cake.wish_started = False
        self.cake_page.cake.flames_on = True
        self.cake_page.cake.extinguish = 0
        self.cake_page.wish_button.setEnabled(True)
        self.cake_page.instruction.setText(
            "Close your eyes, make a wish and click below!"
        )
        self.cake_page.final_message.hide()
        self.cake_page.continue_button.hide()
        self.cake_page.wish_button.show()

        # Reset letter for replay
        self.love_letter_page.index = 0
        self.love_letter_page.letter_label.clear()
        self.love_letter_page.letter_box.hide()
        self.love_letter_page.open_button.show()
        self.love_letter_page.continue_button.hide()
        self.love_letter_page.status.clear()

        # Reset memories slideshow
        self.memories_page.index = 0
        self.memories_page.playing = True
        self.memories_page.play_button.setText("⏸ Pause")
        if self.memories_page.photos:
            self.memories_page.show_photo()

        self.pages.setCurrentIndex(0)


# ==========================================================
# RUN APPLICATION
# ==========================================================

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    window = BirthdaySurprise()
    window.show()

    sys.exit(app.exec_())
