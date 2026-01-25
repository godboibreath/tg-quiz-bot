import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters.command import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

import db
import quiz
from config import API_TOKEN
import utils

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    builder = ReplyKeyboardBuilder()
    builder.add(types.KeyboardButton(text="Начать игру"))
    builder.add(types.KeyboardButton(text="Продолжить игру"))
    builder.add(types.KeyboardButton(text='Статистика'))
    await message.answer("Добро пожаловать в квиз!", reply_markup=builder.as_markup(resize_keyboard=True))

@dp.message(F.text=="Статистика")
@dp.message(Command('stats'))
async def cmd_stats(message: types.Message):
    user_id = utils.extract_user_id(message)
    progress = await db.get_user_progress(user_id)
    if progress is not None:
        await message.answer(
            text=f'''Квиз пройден - {'Да' if progress['is_completed'] else 'Нет'}\nПравильных ответов - {progress['passed']}\nНеправильных ответов - {progress['failed']}
            '''
        )
    else:
        builder = InlineKeyboardBuilder()
        builder.add(types.InlineKeyboardButton(
            text='Начать игру',
        ))
        await message.answer(text='Вы пока не начали квиз. Начните, чтобы собирать статистику по ответам.')

@dp.message(F.text=="Начать игру")
@dp.message(Command("quiz"))
async def cmd_quiz(message: types.Message):
    await message.answer("Давайте начнем квиз!")
    user_id = utils.extract_user_id(message)
    question_data = await quiz.start(user_id)
    keyboard = utils.generate_quiz_options_keyboard(question_data)
    await message.answer(f'{question_data['question']}', reply_markup=keyboard.as_markup())

@dp.message(F.text=='Продолжить игру')
@dp.message(Command('continue'))
async def cmd_continue(message: types.Message):
    user_id = utils.extract_user_id(message)
    question_data = await quiz.get_next_question(user_id)
    keyboard = utils.generate_quiz_options_keyboard(question_data)
    await message.answer(text=f'{question_data['question']}', reply_markup=keyboard.as_markup())

@dp.callback_query(F.data == 'right')
async def right_answer(cb: types.CallbackQuery):
    user_id = utils.extract_user_id(cb)
    await cb.bot.edit_message_reply_markup(
        chat_id=user_id,
        message_id=cb.message.message_id,
        reply_markup=None
    )
    is_completed = await quiz.set_passed(user_id)
    if is_completed:
        await cb.message.answer(text='Квиз полностью пройден')
    else:
        data = await quiz.get_next_question(user_id)
        keyboard = utils.generate_quiz_options_keyboard(data)
        await cb.message.answer(text=f'{data['question']}', reply_markup=keyboard.as_markup())

@dp.callback_query(F.data == 'wrong')
async def wrong_answer(cb: types.CallbackQuery):
    user_id = utils.extract_user_id(cb)
    await cb.bot.edit_message_reply_markup(
        chat_id=user_id,
        message_id=cb.message.message_id,
        reply_markup=None
    )
    data = await quiz.get_question(user_id)
    right_option = data['correct']
    right_option_name = data['options'][right_option]
    await cb.answer(text=f'Неправильно! Правильный ответ - {right_option_name}')
    is_completed = await quiz.set_failed(user_id)
    if is_completed:
        await cb.message.answer(text='Квиз полностью пройден')
    else:
        next_question = await quiz.get_next_question(user_id)
        keyboard = utils.generate_quiz_options_keyboard(next_question)
        await cb.message.answer(text=f'{next_question['question']}', reply_markup=keyboard.as_markup())

@dp.message(Command('info'))
async def info(message: types.Message):
    await message.answer(text="Бот с квизом по Python, создан для отработки навыков работы с asyncio")

async def main():
    await db.create_table()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())