import os
from dotenv import load_dotenv

load_dotenv()


API_TOKEN = os.getenv('API_TOKEN')
IS_CLOUD=os.getenv('IS_CLOUD')
YDB_DATABASE = os.getenv('YDB_DATABASE')
YDB_ENDPOINT = os.getenv('YDB_ENDPOINT')

DB_NAME = 'gbb_quiz_bot.db'

# todo rubtsov переписать модуль на ORM с дбавлением этого массива в БД
QUIZ_QUESTIONS = [
    {
        'question': 'Что такое Python?',
        'options': ['Язык программирования', 'Тип данных', 'Музыкальный инструмент', 'Змея на английском'],
        'correct': 0
    },
    {
        'question': 'Какая типизация в Python?',
        'options': ['Слабая', 'Сильная'],
        'correct': 1,
    },
    {
        'question': 'Какой тип данных используется для хранения целых чисел?',
        'options': ['int', 'float', 'str', 'natural'],
        'correct': 0,
    },
    {
        'question': 'Реализуют ли списки (list) в Python структуру данных массив?',
        'options': ['Да', 'Нет'],
        'correct': 1,
    },
    {
        'question': 'Ключевое слово для объявления функции?',
        'options': ['function', 'func', 'def', 'Ключевого слова нет'],
        'correct': 2,
    },
    {
        'question': 'Есть ли Python garbage collector?',
        'options': ['Да', 'Нет'],
        'correct': 0,
    },
    {
        'question': 'Какой метод используется для конструирования объектов?',
        'options': ['Метод с названием класса', '__create__', '__init__', '__new__'],
        'correct': 2,
    },
    {
        'question': 'Какой код соответствует созданию объекта?',
        'options': ['new Instance()', 'make Instance()', 'Instance()', 'Нет правильного ответа'],
        'correct': 3
    },
    {
        'question': 'Какой метод используется для добавления элемента в список?',
        'options': ['append', 'push', 'put'],
        'correct': 0,
    },
    {
        'question': 'Поддерживается ли цикл do while?',
        'options': ['Да', 'Нет'],
        'correct': 1,
    }
]