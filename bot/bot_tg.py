import os

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand, BotCommandScopeDefault
from aiogram.methods.set_my_commands import SetMyCommands
from bot.handlers import router
from database.db import start_db
from dotenv import load_dotenv

bot = Bot(token=os.getenv('TOKEN'))
dp = Dispatcher()

dp.include_router(router)


async def main():
    load_dotenv()
    await start_db()
    result: bool = await bot(SetMyCommands(
        commands=[BotCommand(command='start', description='Старт')],
        scope=BotCommandScopeDefault())
    )
    await dp.start_polling(bot)
