import aiosqlite
from config import DB_NAME

async def create_table():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''
            create table if not exists quiz_state (user_id integer primary key, question_index integer)
        ''')
        await db.execute('''
            create table if not exists users_progress (
                         progress_id integer primary key,
                         is_completed interger default 0,
                         passed integer default 0,
                         failed interger default 0,
                         user_id integer not null unique
                         )
        ''')
        await db.commit()

async def update_quiz_state(user_id: int, index: int):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''
            insert or replace into quiz_state (user_id, question_index) values (?, ?)
        ''', (user_id, index))
        await db.commit()

async def get_question_index_by_user_id(user_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('''
                                    select * from quiz_state where user_id = (?)
                            ''', (user_id, )) as cursor:
            result = await cursor.fetchone()
            if result is not None:
                return result[1]
            else:
                return 0

async def get_user_progress(user_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('''
                                select * from users_progress where user_id = (?)
                        ''', (user_id,)) as cursor:
            result = await cursor.fetchone()
            return {
                'progress_id': result[0],
                'is_completed': result[1],
                'passed': result[2],
                'failed': result[3],
                'user_id': result[4],
            } if result is not None else None


async def update_user_progress(user_id: int, is_completed: bool = False, passed: int = 0, failed: int = 0):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''
                    insert or replace into users_progress (user_id, is_completed, passed, failed)
                         values (?, ?, ?, ?)
                ''', (user_id, is_completed, passed, failed))
        await db.commit()
