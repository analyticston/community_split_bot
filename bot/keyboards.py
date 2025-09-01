from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
import database.requests as rq
from bot.texts import texts


# ✅ Клавиатура главной страницы
async def get_main_keyboard() -> InlineKeyboardMarkup:
    inline_keyboard = [
        # [InlineKeyboardButton(text='⚜️ Все продукты ⚜️', callback_data='all_products')],
        [InlineKeyboardButton(text='💎 Premium (Все сообщества) 💎', callback_data='premium_tariff')],
        [InlineKeyboardButton(text='🔐 Личный кабинет 🔐', callback_data='personal_account')],
        [InlineKeyboardButton(text='🦾 Сообщество 🦾', url='https://t.me/community_split')]

    ]
    return InlineKeyboardMarkup(
        inline_keyboard=inline_keyboard,
        resize_keyboard=True,
        input_field_placeholder="Выберите пункт меню"
    )


# async def get_all_product_keyboard() -> InlineKeyboardMarkup:
#     inline_keyboard = [
#         [InlineKeyboardButton(text='💎 Premium (Все сообщества) 💎', callback_data='premium_tariff')],
#         [InlineKeyboardButton(text='💰 Инвест сообщества 💰', callback_data='invest_tariff')],
#         [InlineKeyboardButton(text='📈 Трейдинг сообщества 📈', callback_data='trading_tariff')],
#         [InlineKeyboardButton(text='🪂 Аирдроп сообщества 🪂', callback_data='drops_tariff')],
#         [InlineKeyboardButton(text='⇦ Назад', callback_data='main_back')]
#     ]
#
#     return InlineKeyboardMarkup(
#         inline_keyboard=inline_keyboard,
#         resize_keyboard=True,
#         input_field_placeholder="Выберите пункт меню"
#     )


# ✅ Клавиатура выбора ДЛИТЕЛЬНОСТИ ТАРИФА
async def get_premium_tariff_keyboard() -> InlineKeyboardMarkup:
    inline_keyboard = [
        [InlineKeyboardButton(text=texts['tariff_1m'], callback_data='premium_1m')],
        [InlineKeyboardButton(text=texts['tariff_3m'], callback_data='premium_3m')],
        [InlineKeyboardButton(text=texts['tariff_6m'], callback_data='premium_6m')],
        [InlineKeyboardButton(text=texts['tariff_12m'], callback_data='premium_12m')],
        [InlineKeyboardButton(text='⇦ Назад', callback_data='main_back')]
    ]

    return InlineKeyboardMarkup(
        inline_keyboard=inline_keyboard,
        resize_keyboard=True,
        input_field_placeholder="Выберите пункт меню"
    )


# ✅ Обратно на страницу PREMIUM TARIFF
async def get_back_to_premium_tariff() -> InlineKeyboardMarkup:
    inline_keyboard = [
        [InlineKeyboardButton(text='👥 Поможем с оплатой 👥', callback_data='help_me')],
        [InlineKeyboardButton(text='⇦ Назад', callback_data='premium_tariff')]
    ]
    return InlineKeyboardMarkup(
        inline_keyboard=inline_keyboard,
        resize_keyboard=True,
        input_field_placeholder="Выберите пункт меню"
    )


# ✅ Клавиатура ЛИЧНЫЙ КАБИНЕТ
async def get_personal_account_keyboard() -> InlineKeyboardMarkup:
    inline_keyboard = [
        [InlineKeyboardButton(text='🔐 Мои подписки 🔐', callback_data='my_products')],
        [InlineKeyboardButton(text='🤑 Реферальная программа 🤑', callback_data='referral_program')],
        [InlineKeyboardButton(text='👥 Помощь 👥', callback_data='help_me')],
        [InlineKeyboardButton(text='⇦ Назад', callback_data='main_back')]
    ]

    return InlineKeyboardMarkup(
        inline_keyboard=inline_keyboard,
        resize_keyboard=True,
        input_field_placeholder="Выберите пункт меню"
    )


async def get_my_products_keyboard() -> InlineKeyboardMarkup:
    inline_keyboard = [
        [InlineKeyboardButton(text='⇦ Назад', callback_data='main_back')]
    ]

    return InlineKeyboardMarkup(
        inline_keyboard=inline_keyboard,
        resize_keyboard=True,
        input_field_placeholder="Выберите пункт меню"
    )


# async def get_help_me_keyboard() -> InlineKeyboardMarkup:
#     inline_keyboard = [
#         [InlineKeyboardButton(text='⇦ Назад', callback_data='main_back')]
#     ]
#
#     return InlineKeyboardMarkup(
#         inline_keyboard=inline_keyboard,
#         resize_keyboard=True,
#         input_field_placeholder="Выберите пункт меню"
#     )


# async def get_back_to_tariff_keyboard(tariff: str) -> InlineKeyboardMarkup:
#     inline_keyboard = [
#         [InlineKeyboardButton(text='💳 Оплатить', callback_data='payment')],
#         [InlineKeyboardButton(text='⇦ Назад', callback_data=tariff)]
#     ]
#     return InlineKeyboardMarkup(
#         inline_keyboard=inline_keyboard,
#         resize_keyboard=True,
#         input_field_placeholder="Выберите пункт меню"
#     )


async def get_verification_keyboard() -> InlineKeyboardMarkup:
    inline_keyboard = [
        [InlineKeyboardButton(text='✅ Подтвердить', callback_data='confirm_payment')],
        [InlineKeyboardButton(text='🚫 Отказать', callback_data='reject_payment')],
    ]
    return InlineKeyboardMarkup(
        inline_keyboard=inline_keyboard
    )

# async def get_referral_keyboard() -> InlineKeyboardMarkup:
#     inline_keyboard = [
#         [InlineKeyboardButton(text='🤝 Обсудить детали 🤝', callback_data='help_me')],
#         [InlineKeyboardButton(text='💵 Вывести доход (скоро) 💵', callback_data='withdrawal')],
#         [InlineKeyboardButton(text='⇦ Назад', callback_data='main_back')]
#     ]
#
#     return InlineKeyboardMarkup(
#         inline_keyboard=inline_keyboard,
#         resize_keyboard=True,
#         input_field_placeholder="Выберите пункт меню"
#     )
