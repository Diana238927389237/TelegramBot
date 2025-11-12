from aiogram import F, Router, types

router = Router()


@router.message(F.text == "Библиотека")
async def catalog(messege: types.Message):
    await messege.answer(
        "Выбери категорию, чтобы получить подробную информацию:",
        reply_markup=types.InlineKeyboardMarkup(
            inline_keyboard=[
                [types.InlineKeyboardMarkup(text="Личный кабинет читателя", callback_data="1")]
            ]
        )
    )