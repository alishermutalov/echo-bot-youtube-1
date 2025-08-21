from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio
from conf import BOT_TOKEN

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command('start'))
async def cmd_start(message:types.Message):
    await message.answer(text="Salom, bu men yaratgan birinchi bot🤖")
    
@dp.message()
async def echo(message:types.Message):
    await message.answer(text=message.text)
    
    
async def main():
    await dp.start_polling(bot)
    
if __name__=='__main__':
    asyncio.run(main())