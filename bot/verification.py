import os
import json
import requests
from dotenv import load_dotenv
from bot.texts import texts


async def send_verif_message(photo_id: str, username: str, tg_id: int, tariff: str, days: str, price: int) -> None:
    load_dotenv()
    url = f'https://api.telegram.org/bot{os.getenv('TOKEN')}/sendPhoto'
    keyboard = {
        'inline_keyboard': [[
            {
                'text': '✅ Approve',
                'callback_data': 'payment_approved'
            },
            {
                'text': '🚫 Decline',
                'callback_data': 'payment_declined'
            }]
        ]
    }
    data = {
        'photo': photo_id,
        'chat_id': os.getenv('TG_ALERT_CHAT_ID'),
        'caption': texts['verification_message_channel'].format(username=username,
                                                                tg_id=tg_id,
                                                                tariff=tariff,
                                                                days=days,
                                                                price=price),
        'reply_markup': json.dumps(keyboard)
    }
    response = requests.post(url, data=data)

    if response.status_code != 200:
        print('status_code: ', response.status_code)
