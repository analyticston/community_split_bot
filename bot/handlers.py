import os
import json

from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, InputMediaPhoto, ChatJoinRequest
from aiogram.fsm.context import FSMContext
from aiogram.enums import ContentType
from aiogram.fsm.state import State, StatesGroup

from bot.texts import texts
from img.media_id import photo_ids
import database.requests as rq
from bot.verification import send_verif_message
from bot.notification import approved_notification, decline_notification
import bot.keyboards as kb

router = Router()


class Form(StatesGroup):
    waiting_for_photo = State()


# Загрузка json с ценами тарифов
def load_tariffs(path="bot/prices.json"):
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ✅ /start - ГЛАВНОЕ МЕНЮ
@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await rq.set_user(message.from_user.id, message.from_user.username, message.text[7:])
    await message.answer_photo(
        photo=photo_ids['all_products'],
        caption=texts['start'], parse_mode='MarkdownV2',
        reply_markup=await kb.get_main_keyboard()
    )
    await state.clear()


# ✅ ГЛАВНОЕ МЕНЮ
@router.callback_query(F.data == 'main_back')
async def all_products_callback(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=photo_ids['all_products'],
            caption=texts['start'],
            parse_mode='MarkdownV2'
        ),
        reply_markup=await kb.get_main_keyboard()
    )
    await state.clear()


# ✅ ПОМОЩЬ
@router.callback_query(F.data == 'help_me')
async def all_products_callback(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=photo_ids['all_products'],
            caption=texts['help_me'],
            parse_mode='MarkdownV2'
        ),
        reply_markup=await kb.get_my_products_keyboard()
    )
    await state.clear()


# ✅ ЛИЧНЫЙ КАБИНЕТ
@router.callback_query(F.data == 'personal_account')
async def personal_account_callback(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=photo_ids['all_products'],
            caption=texts['personal_account'],
            parse_mode='MarkdownV2'
        ),
        reply_markup=await kb.get_personal_account_keyboard()
    )
    await state.clear()


# ✅ ВЫБОР PREMIUM ТАРИФА
@router.callback_query(F.data.endswith('premium_tariff'))
async def tariff_callback(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=photo_ids['premium_tariff'],
            caption=texts['premium_tariff'],
            parse_mode='MarkdownV2'
        ),
        reply_markup=await kb.get_premium_tariff_keyboard()
    )
    await state.clear()


# ✅ ВЫБОР ДЛИТЕЛЬНОСТИ PREMIUM ТАРИФА
@router.callback_query(lambda F: F.data and F.data.endswith(('premium_1m', 'premium_3m', 'premium_6m', 'premium_12m')))
async def payment_callback(callback: CallbackQuery, state: FSMContext):
    tariffs = load_tariffs()
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=photo_ids['USDT_TRC20'],
            caption=texts['payment_final'].format(tariff=tariffs[callback.data]['tariff_name'],
                                                  period=tariffs[callback.data]['period'],
                                                  discount=tariffs[callback.data]['discount'],
                                                  price=tariffs[callback.data]['price']),
            parse_mode='MarkdownV2'

        ),
        reply_markup=await kb.get_back_to_premium_tariff()
    )
    await state.set_state(Form.waiting_for_photo)
    await state.update_data(tariff_name=tariffs[callback.data]['tariff_name'],
                            period=tariffs[callback.data]['period'],
                            discount=tariffs[callback.data]['discount'],
                            price=tariffs[callback.data]['price'])


# ✅ Ожидание и пересылка чека об оплате
@router.message(Form.waiting_for_photo)
async def check_payment_callback(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    if (message.content_type == ContentType.PHOTO):
        await send_verif_message(photo_id=message.photo[-1].file_id,
                                 username=message.from_user.username,
                                 tg_id=message.from_user.id,
                                 tariff=data['tariff_name'],
                                 days=data['period'],
                                 price=data['price'])
        await message.answer(
            text=texts['success_payment_photo'],
            parse_mode='MarkdownV2'
        )
        await state.clear()
    else:
        await message.answer(
            text=texts['error_payment_photo'],
            parse_mode='MarkdownV2'
        )


# # ДЛИТЕЛЬНОСТЬ ПОДПИСКИ
# @router.callback_query(F.data.startswith('_') & F.data.endswith('m'))
# async def get_payment_page(callback: CallbackQuery):
#     duration = callback.data.title().lower()
#     months = await rq.get_months(duration)
#     discount = await rq.get_discount(duration)
#     price = int(months * await rq.get_price(tariff) * (100 - discount) / 100)
#     await callback.message.edit_media(
#         media=InputMediaPhoto(
#             media=photo_ids[tariff],
#             caption=texts['payment'].format(tariff=await rq.get_tariff_name(tariff),
#                                             days=await rq.get_days(duration),
#                                             price=price,
#                                             discount=discount),
#             parse_mode='MarkdownV2'
#         ),
#         reply_markup=await kb.get_back_to_tariff_keyboard(tariff)
#     )


# # ВСЕ ПРОДУКТЫ (Переход и возврат)
# @router.callback_query(F.data == 'all_products')
# @router.callback_query(F.data == 'tariff_back')
# async def all_products_callback(callback: CallbackQuery):
#     await callback.message.edit_media(
#         media=InputMediaPhoto(
#             media=photo_ids['all_products'],
#             caption=texts['all_products'],
#             parse_mode='MarkdownV2'
#         ),
#         reply_markup=await kb.get_all_product_keyboard()
#     )


# # РЕФЕРАЛКА
# @router.callback_query(F.data == 'referral_program')
# async def all_products_callback(callback: CallbackQuery):
#     referral_id = await rq.get_referral_id(callback.from_user.id)
#     await callback.message.edit_media(
#         media=InputMediaPhoto(
#             media=photo_ids['all_products'],
#             caption=texts['referral_program'].format(referral_id=referral_id,
#                                                      referral_num=await rq.get_referrals(referral_id),
#                                                      available_revenue=await rq.get_referrals_revenue(referral_id),
#                                                      total_revenue=await rq.get_referrals_revenue(referral_id)),
#             parse_mode='MarkdownV2'
#         ),
#         reply_markup=await kb.get_referral_keyboard()
#     )


# # МОИ ПОДПИСКИ
# @router.callback_query(F.data == 'my_products')
# async def all_products_callback(callback: CallbackQuery):
#     subscriptions = await rq.get_my_subscriptions(callback.from_user.id)
#     caption = texts['subscriptions']
#     if len(subscriptions):
#         for i in range(len(subscriptions)):
#             caption += f'▪️ Тариф {subscriptions[i]['name']}\: {subscriptions[i]['end_at'].strftime('%d\-%m\-%Y')}\n'
#     else:
#         caption += texts['empty_subscriptions']
#     await callback.message.edit_media(
#         media=InputMediaPhoto(
#             media=photo_ids['all_products'],
#             caption=caption,
#             parse_mode='MarkdownV2'
#         ),
#         reply_markup=await kb.get_my_products_keyboard()
#     )


@router.callback_query(F.data == 'payment_approved')
async def payment_approved_callback(callback: CallbackQuery):
    media = callback.message.photo[-1].file_id
    arr = callback.message.caption.splitlines()
    telegram_id = arr[3].replace('TG_ID: ', '')
    tariff = arr[4].replace('Tariff: ', '')
    duration = arr[5].replace('Duration: ', '')
    price = int(arr[6].replace('Price: ', '').replace(' USD', ''))
    txn_id = await rq.add_txn_hash(txn_hash=media)
    await rq.add_payment(telegram_id=telegram_id,
                         tariff=tariff,
                         duration=duration,
                         price=price,
                         txn_id=txn_id)
    print(4)
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=callback.message.photo[-1].file_id,
            caption=callback.message.caption + "\n\n✅ Approved"
        )
    )
    print(5)
    await approved_notification(chat_id=telegram_id,
                                tariff_id=await rq.get_tariff_id(tariff))
    print(6)


@router.callback_query(F.data == 'payment_declined')
async def payment_declined_callback(callback: CallbackQuery):
    arr = callback.message.caption.splitlines()
    telegram_id = arr[3].replace('TG_ID: ', '')
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=callback.message.photo[-1].file_id,
            caption=callback.message.caption + "\n\n🚫 Declined"
        )
    )
    await decline_notification(chat_id=telegram_id)


@router.message(F.photo)
async def get_photo_id(message: Message):
    await message.answer(text=f"ID Photo: {message.photo[-1].file_id}")


@router.message(Command('text'))
async def handle_text(message: Message):
    await message.answer(text=texts['test_text'],
                         parse_mode='MarkdownV2')


@router.chat_join_request()
async def approve_chat_join_request(chat_join_request: ChatJoinRequest):
    telegram_id = chat_join_request.from_user.id
    telegram_channel_id = chat_join_request.chat.id
    await rq.get_status_chat_join_request(telegram_id=telegram_id,
                                          telegram_channel_id=telegram_channel_id)
    print(chat_join_request.chat.id)
    print(chat_join_request.chat.id, chat_join_request.from_user.id)
