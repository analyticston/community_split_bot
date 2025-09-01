import os
import requests
from dotenv import load_dotenv
import database.requests as rq


async def approved_notification(chat_id, tariff_id):
    load_dotenv()
    channels = await rq.get_channel_invite_link(tariff_id=tariff_id)
    text = '✅ Платеж подтвержден\.\n\n__Ссылки на наши ресурсы\:__\n\n'
    for channel in channels:
        text += channel['channel_name'] + '\: [ссылка](' + channel['invite_link'] + ')\n'
    url = f'https://api.telegram.org/bot{os.getenv('TOKEN')}/sendMessage'
    data = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'MarkdownV2'
    }
    response = requests.post(url, data=data)

    if response.status_code != 200:
        print('status_code: ', response.status_code)

async def decline_notification(chat_id):
    load_dotenv()
    text = '🚫 __Платеж откланен\.__\n\nСвяжитесь с администрацией\.'
    url = f'https://api.telegram.org/bot{os.getenv('TOKEN')}/sendMessage'
    data = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'MarkdownV2'
    }
    response = requests.post(url, data=data)

    if response.status_code != 200:
        print('status_code: ', response.status_code)