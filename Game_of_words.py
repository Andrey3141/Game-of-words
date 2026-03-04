import os
import random
import sys
from difflib import get_close_matches
from PySide6.QtCore import Qt, QTimer, QUrl
from PySide6.QtGui import QColor, QLinearGradient, QPainter, QBrush, QPalette, QFont
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel, QDialog, QHBoxLayout, QSlider, QMessageBox, QLineEdit, QSpacerItem, QSizePolicy)
from PySide6.QtMultimedia import QSoundEffect, QMediaPlayer, QAudioOutput

class GradientWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.color1 = QColor(139, 0, 0)  # Темно-красный
        self.color2 = QColor(255, 215, 0)  # Золотой
        
    def paintEvent(self, event):
        painter = QPainter(self)
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        gradient.setColorAt(0, self.color1)
        gradient.setColorAt(1, self.color2)
        painter.fillRect(self.rect(), QBrush(gradient))

class MainMenu(GradientWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.initUI()
        
    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(50, 50, 50, 50)
        
        title = QLabel("Главное меню")
        title.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        title.setStyleSheet("""
            font-size: 32px; 
            color: white; 
            font-weight: bold;
            margin-bottom: 40px;
        """)
        layout.addWidget(title)
        
        button_layout = QVBoxLayout()
        button_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        button_layout.setSpacing(20)
        
        self.play_btn = QPushButton("Играть")
        self.settings_btn = QPushButton("Настройки")
        self.exit_btn = QPushButton("Выход")
        
        buttons = [self.play_btn, self.settings_btn, self.exit_btn]
        for btn in buttons:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 150);
                    border: 2px solid white;
                    border-radius: 10px;
                    color: black;
                    font-size: 18px;
                    padding: 10px;
                    min-width: 150px;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 200);
                }
            """)
            btn.setFixedHeight(50)
            button_layout.addWidget(btn)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        layout.addLayout(button_layout)
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        
        self.setLayout(layout)
        
        self.play_btn.clicked.connect(self.parent.show_game_mode_menu)
        self.settings_btn.clicked.connect(self.parent.show_settings)
        self.exit_btn.clicked.connect(self.parent.confirm_exit)

class GameModeMenu(GradientWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.initUI()
        
    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(50, 50, 50, 50)
        
        title = QLabel("Выбор игры")
        title.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        title.setStyleSheet("""
            font-size: 32px; 
            color: white; 
            font-weight: bold;
            margin-bottom: 40px;
        """)
        layout.addWidget(title)
        
        subtitle = QLabel("Выберите игру из списка:")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        subtitle.setStyleSheet("font-size: 18px; color: white; margin-bottom: 20px;")
        layout.addWidget(subtitle)
        
        button_layout = QVBoxLayout()
        button_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        button_layout.setSpacing(20)
        
        # Добавляем кнопку для игры в города
        self.cities_btn = QPushButton("Игра в города")
        self.cities_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 150);
                border: 2px solid white;
                border-radius: 10px;
                color: black;
                font-size: 18px;
                padding: 10px;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 200);
            }
        """)
        self.cities_btn.setFixedHeight(50)
        button_layout.addWidget(self.cities_btn)
        
        # Добавляем кнопку для игры в животных
        self.animals_btn = QPushButton("Игра в животных")
        self.animals_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 150);
                border: 2px solid white;
                border-radius: 10px;
                color: black;
                font-size: 18px;
                padding: 10px;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 200);
            }
        """)
        self.animals_btn.setFixedHeight(50)
        button_layout.addWidget(self.animals_btn)
        
        back_btn = QPushButton("Назад")
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 150);
                border: 2px solid white;
                border-radius: 10px;
                color: black;
                font-size: 18px;
                padding: 10px;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 200);
            }
        """)
        back_btn.setFixedHeight(50)
        button_layout.addWidget(back_btn)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        layout.addLayout(button_layout)
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        
        self.setLayout(layout)
        
        self.cities_btn.clicked.connect(lambda: self.parent.show_player_selection_menu("cities"))
        self.animals_btn.clicked.connect(lambda: self.parent.show_player_selection_menu("animals"))
        back_btn.clicked.connect(self.parent.show_main_menu)

class PlayerSelectionMenu(GradientWidget):
    def __init__(self, parent=None, game_mode="cities"):
        super().__init__(parent)
        self.parent = parent
        self.game_mode = game_mode
        self.initUI()
        
    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(50, 50, 50, 50)
        
        title = QLabel("Игра в города" if self.game_mode == "cities" else "Игра в животных")
        title.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        title.setStyleSheet("""
            font-size: 32px; 
            color: white; 
            font-weight: bold;
            margin-bottom: 20px;
        """)
        layout.addWidget(title)
        
        subtitle = QLabel("Выберите режим игры:")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        subtitle.setStyleSheet("font-size: 18px; color: white; margin-bottom: 30px;")
        layout.addWidget(subtitle)
        
        button_layout = QVBoxLayout()
        button_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        button_layout.setSpacing(20)
        
        self.bot_btn = QPushButton("Играть с ботом")
        self.player_btn = QPushButton("Играть с игроком")
        
        for btn in [self.bot_btn, self.player_btn]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 150);
                    border: 2px solid white;
                    border-radius: 10px;
                    color: black;
                    font-size: 18px;
                    padding: 10px;
                    min-width: 200px;
                }
                QPushButton:hover {
                    background-color: rgba(255, 255, 255, 200);
                }
            """)
            btn.setFixedHeight(50)
            button_layout.addWidget(btn)
        
        back_btn = QPushButton("Назад")
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 150);
                border: 2px solid white;
                border-radius: 10px;
                color: black;
                font-size: 18px;
                padding: 10px;
                min-width: 200px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 200);
            }
        """)
        back_btn.setFixedHeight(50)
        button_layout.addWidget(back_btn)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        layout.addLayout(button_layout)
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        
        self.setLayout(layout)
        
        self.bot_btn.clicked.connect(lambda: self.parent.start_game(with_bot=True, game_mode=self.game_mode))
        self.player_btn.clicked.connect(lambda: self.parent.start_game(with_bot=False, game_mode=self.game_mode))
        back_btn.clicked.connect(self.parent.show_game_mode_menu)

class WordGame(GradientWidget):
    def __init__(self, parent=None, with_bot=True, game_mode="cities"):
        super().__init__(parent)
        self.parent = parent
        self.with_bot = with_bot
        self.game_mode = game_mode
        self.used_words = []
        self.current_player = random.choice(["player", "bot"]) if with_bot else "player1"
        self.all_words = []  # Добавляем список для хранения слов
        self.load_words()  # Теперь этот метод существует
        self.initUI()
        
        self.victory_sound = QSoundEffect()
        if os.path.exists("victory.wav"):
            self.victory_sound.setSource(QUrl.fromLocalFile("victory.wav"))
        self.last_word_label = QLabel("")
        
        if self.current_player == "bot":
            QTimer.singleShot(100, self.bot_turn)
    
    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)
        
        mode_text = f"Режим: Игра в {'города' if self.game_mode == 'cities' else 'животных'} {'с ботом' if self.with_bot else 'с игроком'}"
        self.mode_label = QLabel(mode_text)
        self.mode_label.setStyleSheet("""
            font-size: 20px; 
            color: white; 
            font-weight: bold;
            margin-bottom: 10px;
        """)
        self.mode_label.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        layout.addWidget(self.mode_label)
        
        # Метка для отображения предыдущего слова
        self.previous_word_label = QLabel("")
        self.previous_word_label.setStyleSheet("font-size: 18px; color: white;")
        self.previous_word_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(self.previous_word_label)
        
        self.turn_label = QLabel()
        self.turn_label.setStyleSheet("font-size: 18px; color: white;")
        self.turn_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(self.turn_label)
        
        center_layout = QVBoxLayout()
        center_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter)
        center_layout.setSpacing(15)
        
        self.word_input = QLineEdit()
        self.word_input.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #ccc;
                border-radius: 5px;
                padding: 10px;
                font-size: 16px;
                color: black;
                min-width: 250px;
            }
        """)
        self.word_input.setPlaceholderText(f"Введите {'город' if self.game_mode == 'cities' else 'животное'}...")
        self.word_input.returnPressed.connect(self.submit_word)
        center_layout.addWidget(self.word_input)
        
        self.submit_btn = QPushButton("Подтвердить")
        self.submit_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 150);
                border: 2px solid white;
                border-radius: 10px;
                color: black;
                font-size: 18px;
                padding: 10px;
                min-width: 250px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 200);
            }
        """)
        self.submit_btn.clicked.connect(self.submit_word)
        center_layout.addWidget(self.submit_btn)
        
        back_btn = QPushButton("Назад в меню")
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 150);
                border: 2px solid white;
                border-radius: 10px;
                color: black;
                font-size: 18px;
                padding: 10px;
                min-width: 250px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 200);
            }
        """)
        back_btn.clicked.connect(self.return_to_menu)
        center_layout.addWidget(back_btn)
        
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        layout.addLayout(center_layout)
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        
        self.setLayout(layout)
        
        self.update_turn_label()
    
    def submit_word(self):
        word = self.word_input.text().strip().lower()
        self.word_input.clear()
        
        if not word:
            return
        
        if self.validate_word(word):
            self.used_words.append(word)
            
            # Обновляем метку предыдущего слова
            self.previous_word_label.setText(f"Предыдущее слово: {word.capitalize()}")
            
            if self.with_bot:
                self.current_player = "bot"
                self.update_turn_label()
                QTimer.singleShot(1000, self.bot_turn)
            else:
                player_num = "1" if self.current_player == "player1" else "2"
                self.current_player = "player2" if self.current_player == "player1" else "player1"
                self.update_turn_label()
    
    def bot_turn(self):
        if not self.used_words:
            available_words = [w for w in self.all_words if w not in self.used_words]
            if available_words:
                bot_word = random.choice(available_words)
            else:
                self.game_over("Бот не может сделать ход. Вы выиграли!")
                return
        else:
            last_word = self.used_words[-1]
            last_char = last_word[-1]
            
            if last_char == 'ь':
                last_char = last_word[-2]
            
            available_words = [
                w for w in self.all_words 
                if w not in self.used_words and w[0] == last_char
            ]
            
            if available_words:
                bot_word = random.choice(available_words)
            else:
                self.game_over("Бот не может сделать ход. Вы выиграли!")
                return
        
        self.used_words.append(bot_word)
        self.previous_word_label.setText(f"Предыдущее слово: {bot_word.capitalize()}")
        
        self.current_player = "player"
        QTimer.singleShot(2000, self.update_turn_label)
        
    def load_words(self):
        """Загружает слова в зависимости от режима игры"""
        if self.game_mode == "cities":
            filename = "cities.txt"
            default_words = [
                "москва", "астана", "александрия", "ярославль", "липецк", 
                "киев", "вильнюс", "ставрополь", "люберцы", "самара"
            ]
        else:  # animals
            filename = "animals.txt"
            default_words = [
                "аист", "барсук", "верблюд", "дельфин", "енот", 
                "жираф", "зебра", "индюк", "кенгуру", "лев"
            ]
    
        # Пытаемся загрузить слова из файла
        try:
            with open(filename, "r", encoding="utf-8") as f:
                words = [line.strip().lower() for line in f if line.strip()]
        except FileNotFoundError:
            words = default_words
            # Создаем файл с дефолтными словами
            with open(filename, "w", encoding="utf-8") as f:
                f.write("\n".join(default_words))
    
        self.all_words = list(set(words))  # Удаляем дубликаты

    def return_to_menu(self):
        """Возврат в главное меню"""
        self.parent.show_main_menu()
        # Удаляем текущую игру из стека
        self.parent.stack.removeWidget(self)
        self.deleteLater()
        
    def validate_word(self, word):
        word = word.strip().lower()
    
        # Проверка на повторное использование слова
        if word in self.used_words:
            QMessageBox.warning(self, "Ошибка", "Это слово уже было названо!")
            return False
    
        # Проверка на первую букву (если это не первый ход)
        if self.used_words:
            last_word = self.used_words[-1]
            last_char = last_word[-1]
        
            # Проверка на мягкий знак (берем предпоследнюю букву)
            if last_char == 'ь' or last_char == 'ы':
                last_char = last_word[-2]
        
            if word[0] != last_char:
                QMessageBox.warning(self, "Ошибка", 
                    f"Слово должно начинаться на букву '{last_char.upper()}'!")
                return False
    
        # Проверка на существование слова
        if word not in self.all_words:
            similar_words = get_close_matches(word, self.all_words, n=1, cutoff=0.7)
        
            if similar_words:
                reply = QMessageBox.question(
                    self, "Неизвестное слово", 
                    f"Я не знаю такого {'города' if self.game_mode == 'cities' else 'животного'}. Возможно вы имели в виду '{similar_words[0].capitalize()}'?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                )
            
                if reply == QMessageBox.StandardButton.Yes:
                    return True  # Принимаем предложенное слово
                else:
                    reply = QMessageBox.question(
                        self, "Неизвестное слово", 
                        f"Добавить это {'город' if self.game_mode == 'cities' else 'животное'} в словарь?",
                        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                    )
                
                    if reply == QMessageBox.StandardButton.Yes:
                        self.update_word_list(word)
                        return True
                    else:
                        return False
            else:
                reply = QMessageBox.question(
                    self, "Неизвестное слово", 
                    f"Я не знаю такого {'города' if self.game_mode == 'cities' else 'животного'}. Добавить его в словарь?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                )
            
                if reply == QMessageBox.StandardButton.Yes:
                    self.update_word_list(word)
                    return True
                else:
                    return False
    
        return True
    
    def game_over(self, message):
        if os.path.exists("victory.wav"):
            self.victory_sound.play()
        
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Игра окончена")
        msg_box.setText(message)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.buttonClicked.connect(self.return_to_menu)
        msg_box.exec()
        
    def update_turn_label(self):
        """Обновляет метку с указанием текущего игрока"""
        if self.with_bot:
            if self.current_player == "player":
                self.turn_label.setText("Ваш ход!")
                self.word_input.setEnabled(True)
                self.submit_btn.setEnabled(True)
            else:
                self.turn_label.setText("Ход бота...")
                self.word_input.setEnabled(False)
                self.submit_btn.setEnabled(False)
        else:
            player_num = "1" if self.current_player == "player1" else "2"
            self.turn_label.setText(f"Ход игрока {player_num}")
            self.word_input.setEnabled(True)
            self.submit_btn.setEnabled(True)
        
    def update_word_list(self, new_word):
        """Обновляет список слов после добавления нового"""
        self.all_words.append(new_word.lower())
        filename = "cities.txt" if self.game_mode == "cities" else "animals.txt"
    
        # Перечитываем файл, чтобы убедиться, что у нас актуальные данные
        try:
            with open(filename, "r", encoding="utf-8") as f:
                existing_words = [line.strip().lower() for line in f if line.strip()]
        except FileNotFoundError:
            existing_words = []
    
        # Если слова еще нет в файле, добавляем его
        if new_word.lower() not in existing_words:
            with open(filename, "a", encoding="utf-8") as f:
                f.write(f"\n{new_word.lower()}")
    
        # Обновляем список слов в памяти
        self.all_words = list(set(existing_words + [new_word.lower()]))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Игра в слова")
        self.setFixedSize(800, 600)
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        self.stack = QVBoxLayout(self.central_widget)
        self.stack.setContentsMargins(0, 0, 0, 0)
        
        self.main_menu = MainMenu(self)
        self.game_mode_menu = GameModeMenu(self)
        self.player_selection_menu = None
        
        self.stack.addWidget(self.main_menu)
        self.stack.addWidget(self.game_mode_menu)
        
        self.init_sounds()
        self.show_main_menu()
    
    def init_sounds(self):
        self.button_sound = QSoundEffect()
        if os.path.exists("button_click.wav"):
            self.button_sound.setSource(QUrl.fromLocalFile("button_click.wav"))
        
        self.music_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.music_player.setAudioOutput(self.audio_output)
        
        if os.path.exists("background_music.wav"):
            self.music_player.setSource(QUrl.fromLocalFile("background_music.wav"))
        
        self.button_sound.setVolume(0.5)
        self.audio_output.setVolume(0.3)
        
        self.music_player.play()
        self.music_player.mediaStatusChanged.connect(self.handle_music_status)
    
    def handle_music_status(self, status):
        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self.music_player.setPosition(0)
            self.music_player.play()
    
    def play_button_sound(self):
        if self.button_sound.source().isValid():
            self.button_sound.play()
    
    def show_main_menu(self):
        # Сначала скрываем все виджеты
        for i in range(self.stack.count()):
            widget = self.stack.itemAt(i).widget()
            if widget:
                widget.hide()
        
        # Показываем главное меню
        self.main_menu.show()
        
        # Очищаем стек от лишних виджетов (кроме главного меню и меню выбора режима)
        widgets_to_keep = [self.main_menu, self.game_mode_menu]
        for i in reversed(range(self.stack.count())):
            widget = self.stack.itemAt(i).widget()
            if widget and widget not in widgets_to_keep:
                widget.deleteLater()
                self.stack.removeWidget(widget)
    
    def show_game_mode_menu(self):
        self.play_button_sound()
        self.main_menu.hide()
        self.game_mode_menu.show()
    
    def show_player_selection_menu(self, game_mode):
        self.play_button_sound()
        self.player_selection_menu = PlayerSelectionMenu(self, game_mode)
        self.stack.addWidget(self.player_selection_menu)
        
        self.main_menu.hide()
        self.game_mode_menu.hide()
        self.player_selection_menu.show()
    
    def show_settings(self):
        self.play_button_sound()
        settings_dialog = SettingsDialog(self)
        settings_dialog.exec()
    
    def confirm_exit(self):
        self.play_button_sound()
        dialog = ExitConfirmationDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.close()
    
    def start_game(self, with_bot=True, game_mode="cities"):
        self.current_game = WordGame(self, with_bot, game_mode)
        self.stack.addWidget(self.current_game)
        
        self.main_menu.hide()
        self.game_mode_menu.hide()
        if self.player_selection_menu:
            self.player_selection_menu.hide()
        
        self.current_game.show()
        self.music_player.pause()
        
class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.setWindowTitle("Настройки")
        self.setFixedSize(400, 300)
        
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(50, 50, 50))
        self.setPalette(palette)
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        music_label = QLabel("Громкость музыки:")
        music_label.setStyleSheet("font-size: 16px; color: white;")
        self.music_slider = QSlider(Qt.Orientation.Horizontal)
        self.music_slider.setRange(0, 100)
        self.music_slider.setValue(int(self.parent.music_player.audioOutput().volume() * 100))
        
        sound_label = QLabel("Громкость звуков:")
        sound_label.setStyleSheet("font-size: 16px; color: white;")
        self.sound_slider = QSlider(Qt.Orientation.Horizontal)
        self.sound_slider.setRange(0, 100)
        self.sound_slider.setValue(int(self.parent.button_sound.volume() * 100))
        
        back_btn = QPushButton("Назад")
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #666;
                border: 1px solid #555;
                border-radius: 5px;
                color: white;
                font-size: 18px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #777;
            }
        """)
        back_btn.setFixedHeight(40)
        back_btn.clicked.connect(self.accept)
        
        layout.addWidget(music_label)
        layout.addWidget(self.music_slider)
        layout.addWidget(sound_label)
        layout.addWidget(self.sound_slider)
        layout.addStretch()
        layout.addWidget(back_btn)
        
        self.setLayout(layout)
        
        self.music_slider.valueChanged.connect(self.update_music_volume)
        self.sound_slider.valueChanged.connect(self.update_sound_volume)
        
    def update_music_volume(self, value):
        self.parent.music_player.audioOutput().setVolume(value / 100)
        
    def update_sound_volume(self, value):
        self.parent.button_sound.setVolume(value / 100)

class ExitConfirmationDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Подтверждение выхода")
        self.setFixedSize(400, 200)
        
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(50, 50, 50))
        self.setPalette(palette)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        
        label = QLabel("Вы точно хотите покинуть игру?")
        label.setStyleSheet("font-size: 18px; color: white;")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)
        
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(20)
        
        yes_btn = QPushButton("Да")
        no_btn = QPushButton("Нет")
        
        for btn in [yes_btn, no_btn]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #666;
                    border: 1px solid #555;
                    border-radius: 5px;
                    color: white;
                    font-size: 16px;
                    padding: 8px 16px;
                }
                QPushButton:hover {
                    background-color: #777;
                }
            """)
            btn.setFixedSize(100, 40)
            btn_layout.addWidget(btn)
        
        yes_btn.clicked.connect(self.accept)
        no_btn.clicked.connect(self.reject)
        
        layout.addLayout(btn_layout)
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
