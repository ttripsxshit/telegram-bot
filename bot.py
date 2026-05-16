import asyncio
from aiogram import Bot, Dispatcher, types

TOKEN = "8645228770:AAHX9hYBeAt2HhR9G3854uj1uba0jmr0sWI"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def echo(message: types.Message):
    await message.answer("Я живой 🤖")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())