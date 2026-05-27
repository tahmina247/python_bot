import asyncio
import aiogram
import random
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

TOKEN = '7624281877:AAHCsWRB_sO8BOhrsEIYUMO2VLTMRPtXDNo'

bot = Bot(TOKEN)
dp = Dispatcher()


@dp.message(Command('start'))
async def send_message(message: Message):
    await message.answer(f'Hello! {message.from_user.first_name}😊, write number')


# @dp.message()
# async def check_polindrom(message:Message):
#     word = message.text.lower()
#
#     if word == word[::-1]:
#         await message.answer('полиндром ✅')
#     else:
#         await message.answer("полиндром эмес ❌")
#


# @dp.message()
# async def check_number(message: Message):
#     number = int(message.text)
#
#     if number % 2 == 0:
#         await message.answer('жуп сан')
#     else:
#         await message.answer('так сан')
#
#
# secret_number = random.randint(1, 100)
# count = 1
#
#
# @dp.message()
# async def get_numbers(message: Message):
#     global count
#     number = int(message.text)
#
#     if number > secret_number:
#         await message.answer('Сиз жазган сан чон  🤨')
#     elif number < secret_number:
#         await message.answer('Сиз жазган сан кичине  😐')
#     else:
#         await message.answer(f'Куттуктайбыз сиз {secret_number} санын {count} иретте таптыныз 🤩')
#     count += 1


# @dp.message()
# async def get_name(message: Message):
#     name = message.text
#
#     for i in name:
#         await message.answer(i)


@dp.message()
async def collect_nums(message: Message):
    nums = int(message.text)

    total = []
    for i in nums:
        if i % 2 == 0:
            total.append(i)
    await message.answer(total)




async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
