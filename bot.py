import asyncio
import logging
import json
from aiogram import Bot, Dispatcher, types

from config import API_TOKEN, IS_CLOUD
from controllers import router

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

dp.include_router(router)



async def proccess_event(event):
    update = types.Update.model_validate(json.loads(event['body']), context={"bot": bot})
    await dp.feed_update(bot, update)

async def webhook(event, ctx):
    if event['httpMethod'] == 'POST':
        await proccess_event(event)
        return {'statusCode': 200, 'body': 'ok'}
    return {'statusCode': 405}


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    if IS_CLOUD:
        asyncio.run(main())
    else:
        webhook()