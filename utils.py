from aiogram import types
from aiogram.utils.keyboard import KeyboardBuilder, InlineKeyboardBuilder, ReplyKeyboardBuilder

def extract_user_id(message: types.Message | types.CallbackQuery):
    return message.from_user.id

def generate_quiz_options_keyboard(question_data) -> InlineKeyboardBuilder:
    options = question_data['options']
    right_answer = options[question_data['correct']]
    builder = InlineKeyboardBuilder()
    for item in options:
        builder.add(
            types.InlineKeyboardButton(
                text=item,
                callback_data='right' if item == right_answer else 'wrong'
            )
        )
    builder.adjust(1)
    return builder