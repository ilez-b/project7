import os
import random
import sys

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
WORDS_FILE = os.path.join(BASE_DIR, "words.txt")
STAGES_DIR = os.path.join(BASE_DIR, "stages")

DEFAULT_WORDS = [
    "КОМПЬЮТЕР|Электронная машина для вычислений",
    "ПРОГРАММИРОВАНИЕ|Процесс написания программ",
    "ПИТОН|Язык программирования, модный и простой",
    "ТЕЛЕВИЗОР|Устройство для просмотра передач",
    "КОНФЕТА|Сладкое лакомство",
]

DEFAULT_STAGES = [
r""" 
  +---+
  |   |
      |
      |
      |
      |
=========""",
r""" 
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
r""" 
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
r""" 
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
r""" 
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
r""" 
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
r""" 
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
========="""
]

def ensure_files_exist():
    if not os.path.exists(WORDS_FILE):
        with open(WORDS_FILE, "w", encoding="utf-8") as f:
            f.write("\n".join(DEFAULT_WORDS))
    if not os.path.exists(STAGES_DIR):
        os.makedirs(STAGES_DIR)
    for i, content in enumerate(DEFAULT_STAGES):
        path = os.path.join(STAGES_DIR, f"{i}.txt")
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(content.lstrip("\n"))

def load_words():
    words = []
    with open(WORDS_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "|" in line:
                word, desc = line.split("|", 1)
            else:
                word, desc = line, ""
            words.append((word.strip().upper(), desc.strip()))
    if not words:
        raise RuntimeError("Файл слов пуст.")
    return words

def load_stages():
    files = [n for n in os.listdir(STAGES_DIR) if n.endswith(".txt")]
    files.sort(key=lambda n: int(os.path.splitext(n)[0]) if os.path.splitext(n)[0].isdigit() else n)
    stages = []
    for name in files:
        path = os.path.join(STAGES_DIR, name)
        with open(path, "r", encoding="utf-8") as f:
            stages.append(f.read())
    if not stages:
        raise RuntimeError("Нет файлов стадий.")
    return stages

def choose_word(words):
    return random.choice(words)

def display_state(stages, wrong_count, revealed, guessed_letters, desc):
    os.system("cls" if os.name == "nt" else "clear")
    idx = min(wrong_count, len(stages)-1)
    print(stages[idx])
    print()
    print("Описание:", desc)
    print("Слово:", " ".join(revealed))
    print("Угаданные буквы:", " ".join(sorted(guessed_letters)))
    print(f"Ошибок: {wrong_count} из {len(stages)-1}")
    print()

def game_loop():
    ensure_files_exist()
    words = load_words()
    stages = load_stages()
    max_wrong = len(stages) - 1
    word, desc = choose_word(words)
    word_chars = list(word)
    revealed = [c if not c.isalpha() else "_" for c in word_chars]
    guessed = set()
    wrong = 0
    while True:
        display_state(stages, wrong, revealed, guessed, desc)
        if "_" not in revealed:
            print("Поздравляю! Вы угадали слово:", word)
            break
        if wrong >= max_wrong:
            print("Виселица завершилась. Слово было:", word)
            break
        guess = input("Введите букву или слово: ").strip().upper()
        if not guess:
            continue
        if len(guess) == 1:
            if not guess.isalpha():
                input("Нажмите Enter...")
                continue
            if guess in guessed:
                input("Уже пробовали. Enter...")
                continue
            guessed.add(guess)
            if guess in word_chars:
                for i, ch in enumerate(word_chars):
                    if ch == guess:
                        revealed[i] = guess
            else:
                wrong += 1
        else:
            if guess == word:
                revealed = list(word_chars)
                display_state(stages, wrong, revealed, guessed, desc)
                print("Абсолютно верно!")
                break
            else:
                wrong += 1

if __name__ == "__main__":
    try:
        game_loop()
    except Exception as e:
        print("Ошибка:", e)
        sys.exit(1)
