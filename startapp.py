import asyncio
import logging

from bot.bot_tg import main

if __name__ == '__main__':
    logging.basicConfig(filename='community_split.log',
                        level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exiting...')
