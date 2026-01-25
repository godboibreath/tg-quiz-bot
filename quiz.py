import db
from config import QUIZ_QUESTIONS


async def start(user_id: int):
    question_index = 0
    await db.update_quiz_state(user_id, question_index)
    await db.update_user_progress(user_id)
    question = await get_question(user_id)
    return question

async def get_question(user_id: int):
    question_index = await db.get_question_index_by_user_id(user_id)
    data = QUIZ_QUESTIONS[question_index]
    return data

async def is_completed(user_id: int):
    question_index = await db.get_question_index_by_user_id(user_id)
    return question_index == (len(QUIZ_QUESTIONS) - 1)

async def get_next_question(user_id: int):
    try:
        question_index = await db.get_question_index_by_user_id(user_id)
        next_question_index = question_index + 1
        await db.update_quiz_state(user_id, next_question_index)
        return QUIZ_QUESTIONS[next_question_index]
    except Exception as e:
        return None

async def set_passed(user_id: int):
    progress = await db.get_user_progress(user_id)
    is_completed_value = await is_completed(user_id)
    if progress is not None:
        await db.update_user_progress(user_id, is_completed_value, progress['passed'] + 1, progress['failed'])
    else:
        await db.update_user_progress(user_id, False, 1, 0)
    return is_completed_value

async def set_failed(user_id: int):
    progress = await db.get_user_progress(user_id)
    is_completed_value = await is_completed(user_id)
    if progress is not None:
        await db.update_user_progress(user_id, is_completed_value, progress['passed'], progress['failed'] + 1)
    else:
        await db.update_user_progress(user_id, False, 0, 1)
    return is_completed_value