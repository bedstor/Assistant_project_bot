# Импортируем все нужные библиотеки
import sqlite3
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import TOKEN


# Подключение к базе и курсор
db = sqlite3.connect('assistant_base.db')
cursor = db.cursor()

# Создаём таблицу
cursor.execute('''CREATE TABLE IF NOT EXISTS staff (
               name TEXT NOT NULL,
               position TEXT,
               registration_date DATE)''')


# Токен и диспетчер
bot = Bot(token=TOKEN)
dp = Dispatcher()


# Декоратор (инстуркция для диспетрчера)
@dp.message(Command("start"))
# async def - создаём функцию - 'официанта'
async def start_command(message: types.Message):
    # Достаём имя
    if message.from_user:
        user_name = message.from_user.full_name
    cursor.execute("INSERT INTO staff (name, position, registration_date) VALUES (?, ?,  DATE('now'))",
                   (user_name, 'Не указано')
)
    db.commit()
    # Отправляем ответ (ждём ответ от серверов telegram)
    await message.answer(f'Привет, {user_name}! Я внёс тебя в список ассистнета.')


# Функция для заупска бота
async def main():
    print("Бот запущен и готов к работе!")
    await dp.start_polling(bot)


# Запускаем бота
if __name__ == '__main__':
    asyncio.run(main())