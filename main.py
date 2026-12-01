import asyncio

from aiogram import Bot, Dispatcher, F 
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

import logging
logging.basicConfig(level=logging.INFO)

TOKEN = "8871757946:AAFkhQJTQgOXAyQU9qAQOLyfGm-5iiRJa_Q"
ADMINS = [-5294370229]

bot = Bot(token=TOKEN)
dp = Dispatcher()
users = {}

@dp.message(CommandStart())
async def start(message: Message):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Python", callback_data="python"),
                InlineKeyboardButton(text="rus tili", callback_data="russian")
            ],
            [
                InlineKeyboardButton(text="Ingliz tili", callback_data="english"),
                InlineKeyboardButton(text="Grafik dizayn", callback_data="design")
            ]
        ]
    )

    await message.answer(
        "Assalomu alaykum!\n"
        "Botimizga xush kelibsiz!\n\n"
        "Qaysi kursga qo‘shilmoqchisiz?",
        reply_markup=keyboard
    )


@dp.callback_query(F.data == "python")
async def python_button(callback: CallbackQuery):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Ertalab", callback_data="morning")],
            [InlineKeyboardButton(text="Kechqurun", callback_data="evening")]
        ]
    )

    await callback.message.answer(
        "Python kursini tanladingiz!",
        reply_markup=keyboard
    )
    await callback.answer()


@dp.callback_query(F.data == "russian")
async def russian_button(callback: CallbackQuery):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Ertalab", callback_data="morning")],
            [InlineKeyboardButton(text="Kechqurun", callback_data="evening")]
        ]
    )

    await callback.message.answer(
        "Rus tili kursini tanladingiz!",
        reply_markup=keyboard
    )
    await callback.answer()


@dp.callback_query(F.data == "english")
async def english_button(callback: CallbackQuery):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Ertalab", callback_data="morning")],
            [InlineKeyboardButton(text="Kechqurun", callback_data="evening")]
        ]
    )

    await callback.message.answer(
        "Ingliz tili kursini tanladingiz!",
        reply_markup=keyboard
    )
    await callback.answer()


@dp.callback_query(F.data == "design")
async def design_button(callback: CallbackQuery):

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Ertalab", callback_data="morning")],
            [InlineKeyboardButton(text="Kechqurun", callback_data="evening")]
        ]
    )

    await callback.message.answer(
        "Grafik dizayn kursini tanladingiz!",
        reply_markup=keyboard
    )

    await callback.answer()


@dp.callback_query(F.data == "morning")
async def morning_button(callback: CallbackQuery):
    users[callback.from_user.id] = {"vaqt": "Ertalab", "qadam": "ism"}
    await callback.message.answer("Siz ertalabki guruhni tanladingiz!")
    await callback.message.answer("Endi shaxsiy ma'lumotlaringizni yuboring:\n\nIsm va Familiya")
    await callback.answer()


@dp.callback_query(F.data == "evening")
async def evening_button(callback: CallbackQuery):
    users[callback.from_user.id] = {"vaqt": "Kechqurun", "qadam": "ism"}
    await callback.message.answer("Siz kechqurungi guruhni tanladingiz!")
    await callback.message.answer("Endi shaxsiy ma'lumotlaringizni yuboring:\n\nIsm va Familiya")
    await callback.answer()


@dp.message()
async def malumot(message: Message):
    user_id = message.from_user.id

    if user_id not in users:
        return

    qadam = users[user_id]["qadam"]

    if qadam == "ism":
        users[user_id]["ism"] = message.text
        users[user_id]["qadam"] = "telefon"
        inline_keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="Telefon raqamni yuborish", callback_data="send_phone")]
            ]
        )
        await message.answer("Telefon raqamingizni yuboring:", reply_markup=inline_keyboard)

    elif qadam == "telefon":
        users[user_id]["telefon"] = message.text
        users[user_id]["qadam"] = "yosh"
        await message.answer("Yoshingizni yuboring:")

    elif qadam == "yosh":
        users[user_id]["yosh"] = message.text
        users[user_id]["qadam"] = "tugadi"

        await message.answer(
            "Ma'lumotlaringiz qabul qilindi!\n"
            "Tez orada siz bilan bog'lanamiz."
        )

        info = (
            "YANGI O'quvchi\n\n"
            f"Ism: {users[user_id]['ism']}\n"
            f"Telefon: {users[user_id]['telefon']}\n"
            f"Yosh: {users[user_id]['yosh']}\n"
            f"Vaqt: {users[user_id]['vaqt']}\n"
            f"Telegram ID: {user_id}"
        )
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="Tasdiqlash", callback_data=f"agree:{user_id}")],
                [InlineKeyboardButton(text="Bekor qilish", callback_data=f"disagree:{user_id}")]
            ]
        )
        for chat_id in ADMINS:
            await bot.send_message(chat_id, info, reply_markup=keyboard)
    @dp.callback_query(F.data == "agree")
    async def agree(callback: CallbackQuery):
        await callback.message.edit_reply_markup(reply_markup=None)        
        await callback.answer("Tasdiqlandi")

    @dp.callback_query(F.data == "disagree")
    async def disagree(callback: CallbackQuery):
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.answer("Bekor qilindi")

async def main():
    await dp.start_polling(bot)


asyncio.run(main())
