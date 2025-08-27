import asyncio
import logging
import random
import sys
from mimetypes import guess_type
from os import getenv

from aiogram import Bot, Dispatcher, html, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, KeyboardButton, ReplyKeyboardRemove
from aiogram.utils import keyboard
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dotenv import load_dotenv
from numpy.ma.core import resize

load_dotenv()
TOKEN = getenv("BOT_TOKEN")




dp = Dispatcher()

class GameState(StatesGroup):
    guess_num=State()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:

    await message.answer(f"Sallom, {html.bold(message.from_user.full_name)} Gaming_bot ga  hush kelibsiz"
                         f" o'ynash uchun /play kammandasini bosing! ")


@dp.message(Command("play"))
async def add(message: Message):
    await message.answer(" O'ynashni hohlaysizmi?",reply_markup=yes_no())

def yes_no():
    keyboards = ['Ha', 'Yoq']
    builder = ReplyKeyboardBuilder()

    builder.add(
        *[KeyboardButton(text=keyboard) for keyboard in keyboards])
    builder = builder.adjust(2)

    return builder.as_markup(resize_keyboard=True)

@dp.message(F.text=="Ha")
async def yes(message: Message, state:FSMContext):
    await message.answer(f"Men 1 dan 100 gacham soni oylaymani siz topishga harakat qilsiz!",)
    guess_number = random.randint(1,100)
    await state.update_data(guess_number=guess_number, urinish=0)
    await state.set_state(GameState.guess_num)



@dp.message(Command("help"))
async def add(message: Message, state:FSMContext):
    guess_number = random.randint(1, 100)
    await state.update_data(guess_number=guess_number)
    await state.set_state(GameState.guess_num)
    await message.answer(f"Tog'ri javobi {guess_number}")



@dp.message(GameState.guess_num)
async def game(message: Message, state:FSMContext):
    son = message.text
    data = await state.get_data()
    guess_num = data.get("guess_number")

    if not son.isdigit():
        return await message.answer("Iltimios raqam kiriting ")
    son = int(son)
    urunish = data.get("urinish")
    if guess_num == son:
        urunish +=1
        await message.answer(f"Men sizni tabriklayman siz {urunish}ta urunishda toptingiz 🎉")
        await state.clear()
    elif guess_num < son:
        urunish += 1
        await message.answer("Men o'ylagan sonim kichikroq")
    elif guess_num > son:
        urunish += 1
        await message.answer("Men o'ylagan sonim kattaroq")
    await state.update_data(urinish=urunish)


@dp.message(F.text=="Yoq")
async def no(message: Message, state:FSMContext):
    await message.answer(" O'ynash uchun /play kammandasini bosing!!",reply_markup=ReplyKeyboardRemove())


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())