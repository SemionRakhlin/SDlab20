# Бот задаёт вопрос типа Столица Беларуси, ответ: Минск, Москва,
# Могилев, Гомель
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

bot = telebot.TeleBot('8928720854:AAFn24wnD_VBfCO9NBr2Hp09TolbSFKndkM')

quiz = [
    {"question": "Столица Беларуси:",
     "options": ["Минск", "Москва", "Могилев", "Гомель"],
     "answer": "Минск"},
    {"question": "Столица Франции:",
     "options": ["Рим", "Лондон", "Париж", "Токио"],
     "answer": "Париж"},
    {"question": "Столица Великобритании:",
     "options": ["Париж", "Москва", "Лондон", "Гомель"],
     "answer": "Лондон"},
    {"question": "Столица Узбекистана:",
     "options": ["Минск", "Алма-ата", "Ташкент", "Гомель"],
     "answer": "Ташкент"},
    {"question": "Столица Италии:",
     "options": ["Мадрид", "Вашингтон", "Рим", "Хельсинки"],
     "answer": "Рим"},
     {"question": "Столица Германии:",
     "options": ["Мюнхен", "Берлин", "Гамбург", "Кёльн"],
     "answer": "Берлин"},
    {"question": "Столица Испании:",
     "options": ["Барселона", "Валенсия", "Мадрид", "Севилья"],
     "answer": "Мадрид"},
    {"question": "Столица Китая:",
     "options": ["Шанхай", "Пекин", "Гонконг", "Тяньцзинь"],
     "answer": "Пекин"},
    {"question": "Столица Египта:",
     "options": ["Александрия", "Луксор", "Каир", "Гиза"],
     "answer": "Каир"},
    {"question": "Столица Бразилии:",
     "options": ["Рио-де-Жанейро", "Сан-Паулу", "Сальвадор", "Бразилиа"],
     "answer": "Бразилиа"}
]

user_state = {}

def make_keyboard(options):
    kb = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    
    for opt in options:
        kb.add(KeyboardButton(opt))
    
    return kb

def send_question(chat_id, user_id):
    idx = user_state.get(user_id, 0)
    if idx >= len(quiz):
        bot.send_message(chat_id, "Викторина завершена!")
        return

    q = quiz[idx]
    kb = make_keyboard(q['options'])
    bot.send_message(chat_id, q['question'], reply_markup=kb)

def check_answer(user_id, text):
    idx = user_state.get(user_id, 0)
    if idx >= len(quiz):
        return None
    return text == quiz[idx]['answer']

@bot.message_handler(commands=['start'])
def cmd_start(message):
    user_id = message.from_user.id
    user_state[user_id] = 0
    bot.send_message(message.chat.id, "Начинаем викторину!")
    with open("st.jpg", "rb") as photo:
        bot.send_photo(message.chat.id, photo)
    send_question(message.chat.id, user_id)

@bot.message_handler(func=lambda m: True)
def handle_text(message):
    user_id = message.from_user.id
    text = message.text.strip()
    
    if user_id not in user_state:
        bot.send_message(message.chat.id, "Отправьте /start чтобы начать викторину.")
        return
    
    idx = user_state.get(user_id, 0)

    if idx >= len(quiz):
        bot.send_message(message.chat.id, "Викторина завершена. Отправьте /start для повторного запуска.")
        return
    
    correct = check_answer(user_id, text)

    if correct is None:
        bot.send_message(message.chat.id, "Викторина окончена.")
        return

    if correct:
        bot.send_message(message.chat.id, "Верно! 🎉")
    else:
        bot.send_message(message.chat.id, f"Неверно. Правильный ответ: {quiz[idx]['answer']}")
        with open ("metal-pipe-clang.mp3", "rb") as audio:
        
            bot.send_audio(message.chat.id, audio)
    
    user_state[user_id] = idx + 1
    send_question(message.chat.id, user_id)

bot.polling(none_stop=True)