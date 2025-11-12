import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, CallbackQuery
from aiogram.client.bot import DefaultBotProperties
from aiogram.enums import ParseMode

import keyboards as kb

from dotenv import load_dotenv
import os

load_dotenv()
bot = Bot(os.getenv('TOKEN'), default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()



@dp.message(CommandStart())
async def start(message: Message):
    await message.answer('Привет! Я - бот Библиотеки ИТМО. Я расскажу тебе подробно о сервисах и возможностях библиотеки, а также о правилах, которые нужно соблюдать.', reply_markup=kb.startMenu)

@dp.callback_query(F.data=='back_to_startMenu')
async def back_to_startMenu(callback: CallbackQuery):
    await callback.message.answer('Привет! Я - бот Библиотеки ИТМО. Я расскажу тебе подробно о сервисах и возможностях библиотеки, а также о правилах, которые нужно соблюдать.', reply_markup=kb.startMenu)

@dp.callback_query(F.data=='back_to_Menu')
async def back_to_Menu(callback: CallbackQuery):
    await callback.message.answer(f"Выбери категорию, чтобы получить подробную информацию", reply_markup=kb.Menu)


@dp.callback_query(F.data == 'Bible')
async def handle_library(callback: CallbackQuery):
    await callback.message.answer(f"Выбери категорию, чтобы получить подробную информацию", reply_markup=kb.Menu)


@dp.callback_query(F.data == 'personal_cabinet')
async def lk(callback: CallbackQuery):
   await callback.message.answer(f"Выбери вопрос", reply_markup=kb.Answers)

@dp.callback_query(F.data == 'back')
async def lk(callback: CallbackQuery):
   await callback.message.answer(f"Выбери вопрос", reply_markup=kb.Back)

@dp.callback_query(F.data == 'resyrs')
async def lk(callback: CallbackQuery):
   await callback.message.answer(f"Выбери вопрос", reply_markup=kb.Resyrs)

@dp.callback_query(F.data == 'bookrossing')
async def lk(callback: CallbackQuery):
   await callback.message.answer(f"Выбери вопрос", reply_markup=kb.Bookrossing)


@dp.callback_query(F.data=='how_taken')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Для получения читательского билета обратитесь к библиотекарю по адресу Ломоносова, 9, помещ. 1505.")

@dp.callback_query(F.data=='how_find')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Кликните на кнопку “Личный кабинет” на сайте библиотеки или перейдите по ссылке: https://srv.library.itmo.ru/pwb/.")

@dp.callback_query(F.data=='how_literature')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Для получения литературы вы можете обратиться к библиотекарю или оформить заказ через https://srv.library.itmo.ru/pwb/ личный кабинет читателя.")

@dp.callback_query(F.data=='how_available')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Поиск по каталогу библиотеки доступен в личном кабинете читателя: https://srv.library.itmo.ru/pwb.")

@dp.callback_query(F.data=='how_order')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Почти все книги можно взять домой. Книги в единственном экземпляре доступны только для работы в читальном зале, но художественные можно взять на 14 дней.")


@dp.callback_query(F.data=='how_extend')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Напишите на почту библиотеки: library@itmo.ru или позвоните по телефону 8 (812) 480-44-80, доб. 1.")

@dp.callback_query(F.data=='how_where')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"В библиотеке (через станцию самообслуживания или библиотекарю лично), в коворкингах на Кронверкском пр. и ул. Ломоносова через постаматы.")


@dp.callback_query(F.data=='how_missed')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Если книга не сдана вовремя, возможность заказывать книги будет заблокирована. Продлите книгу заранее.")


@dp.callback_query(F.data=='how_need')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Проверьте наличие книги в электронных ресурсах. Если её нет, оформите заявку на приобретение библиотекой новых электронных ресурсов и литературы в ИСУ.")


@dp.callback_query(F.data=='how_electronic')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Установите менеджер электронных ресурсов My Loft. Авторизуйтесь через ITMO.ID, установите расширение в Google Chrome, Яндекс.Браузер или Microsoft Edge и переходите на страницу ресурса, который Вам нужен. Система автоматически распознает Вас как пользователя ИТМО и предоставит доступ к подписке университета..")


@dp.callback_query(F.data=='how_resources')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Полный перечень вы можете найти на странице электронных ресурсов на сайте Библиотеки ИТМО https://lib.itmo.ru/resources.")


@dp.callback_query(F.data=='how_liters')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Необходимо заполнить форму регистрации https://lib.itmo.ru/resources. На почту придет логин и пароль, по которым вы сможете войти на сайт https://www.litres.ru/ и получить доступ к сегменту ЛитРес, который открыт для пользователей ИТМО.")

@dp.callback_query(F.data=='how_device')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"В большинстве баз данных вы можете скачать полный текст на устройство. ЭБС “Юрайт” и сервис ЛитРес предоставляют доступ к документам только на сайте или в мобильном приложении.")

@dp.callback_query(F.data=='how_right')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Вы можете воспользоваться альтернативными ресурсами в открытом доступе: Google Scholar, Semantic Scholar, Dimensions, The Lens, Scilit, Open Alex и др. Также некоторые документы могут быть выложены в виде препринтов на платформе ArXiv.org.")

@dp.callback_query(F.data=='how_register')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Обязательная регистрация потребуется для работы с ЛитРес, CAS SciFinder Discovery Platform и электронной библиотекой eLIBRARY. Также вы можете по желанию оформить личный кабинет в базах, которыми пользуетесь чаще всего.")

@dp.callback_query(F.data=='how_not')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Вы можете оформить запрос на книгу, которой нет в сегменте ЛитРес, доступном пользователям ИТМО, или если книга находится в одном экземпляре и на нее большая очередь. Если стоимость книги менее 350 рублей, запрос будет одобрен автоматически. Если книга стоит дороже, решение о покупке примет библиотекарь. Стоимость книги не должна превышать 1000 рублей.")

@dp.callback_query(F.data=='how_bookrossing')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Тихий коворкинг на Кронверкском пр. 49, (3 этаж, ауд. 1302), Коворкинг ул.Ломоносова 9, лит. М, (3 этаж, ауд. 1303).")

@dp.callback_query(F.data=='how_shared')
async def how_taken_answer(callback: CallbackQuery):
    await callback.message.answer(f"Вы можете принести в буккроссинг ненужные книги (если они не внесены в список запрещенных в РФ) или взять любую из представленных там.")

@dp.callback_query(F.data == 'Services')
async def handle_library(callback: CallbackQuery):
    await callback.message.answer(f"Выбери категорию, чтобы получить подробную информацию", reply_markup=kb.Serves)




@dp.message()
async def echo(message: Message):
    await message.answer(message.text)




async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())