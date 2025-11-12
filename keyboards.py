from aiogram.types import ReplyKeyboardMarkup, InlineKeyboardMarkup, KeyboardButton, InlineKeyboardButton

startMenu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='🖨 Сервисы', callback_data='Services')],
        [InlineKeyboardButton(text='📚 Библиотека', callback_data='Bible')],
        [InlineKeyboardButton(text='✍️ ITMO Authors', callback_data='Authors')]
    ]
)

Menu = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text='Личный кабинет',callback_data='personal_cabinet')],
                     [InlineKeyboardButton(text='Заказ/Возврат литературы',callback_data='back')],
                     [InlineKeyboardButton(text='Электронные ресурсы', callback_data='resyrs')],
                     [InlineKeyboardButton(text='Букроссинг', callback_data='bookrossing')],
                     [InlineKeyboardButton(text='Назад',callback_data='back_to_startMenu')]]
)

Answers = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text='Как получить читательский билет?', callback_data='how_taken')],
                     [InlineKeyboardButton(text='Где найти кабинет читателя?', callback_data='how_find')],
                     [InlineKeyboardButton(text='Назад',callback_data='back_to_Menu')]
    ])

Back = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text='Как получить литературу?', callback_data='how_literature')],
                     [InlineKeyboardButton(text='Как узнать какие книги есть в наличии?', callback_data='how_available')],
                     [InlineKeyboardButton(text='Какие книги можно заказать и взять на руки?', callback_data='how_order')],
                     [InlineKeyboardButton(text='Как продлить книгу?',callback_data='how_extend')],
                     [InlineKeyboardButton(text='Где я могу сдать книгу?',callback_data='how_where')],
                     [InlineKeyboardButton(text='Я просрочил сдачу книги',callback_data='how_missed')],
                     [InlineKeyboardButton(text='В библиотеке нет книги,которая мне нужна', callback_data='how_need')],
                     [InlineKeyboardButton(text='Назад',callback_data='back_to_Menu')]


    ])

Resyrs = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text='Как работать с электронными ресурсами дома?', callback_data='how_electronic')],
                     [InlineKeyboardButton(text='Какие электронные ресурсы есть в ИТМО?', callback_data='how_resources')],
                     [InlineKeyboardButton(text='Как получить книгу в ЛитРес?', callback_data='how_liters')],
                     [InlineKeyboardButton(text='Могу ли я скачать электронную книгу на устройство?',callback_data='how_device')],
                     [InlineKeyboardButton(text='Где я могу найти нужную книгу?',callback_data='how_right')],
                     [InlineKeyboardButton(text='Нужно ли регистрироваться на всех ресурсах?',callback_data='how_register')],
                     [InlineKeyboardButton(text='Нужной мне книги нет в ЛитРес', callback_data='how_not')],
                     [InlineKeyboardButton(text='Назад',callback_data='back_to_Menu')]


    ])


Bookrossing = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text='Где расположен букроссинг?', callback_data='how_bookrossing')],
                     [InlineKeyboardButton(text='Что можно передать в букроссинг?', callback_data='how_shared')],
                     [InlineKeyboardButton(text='Назад',callback_data='back_to_Menu')]


    ])

Serves = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text='ITMO Print',callback_data='personal_cabinet')],
                     [InlineKeyboardButton(text='ITMO Share',callback_data='back')],
                     [InlineKeyboardButton(text='Бронирование помещений', callback_data='resyrs')],
                     [InlineKeyboardButton(text='Коворкинги', callback_data='bycr')],
                     [InlineKeyboardButton(text='Обратная связь', callback_data='bycr')],
                     [InlineKeyboardButton(text='Назад',callback_data='back_to_startMenu')]]
)




