import asyncio
from aiogram import Dispatcher,filters,Bot
from aiogram.types import Message
from aiogram.client.session.aiohttp import AiohttpSession
from aiohttp_socks import ProxyConnector



dp=Dispatcher()
@dp.message(filters.CommandStart())
async def start(message:Message):
    print(message)



async def main():


    bot=Bot(token="8111879052:AAGEYYJ_iXjmVE-SgccCnaCIaVEHIMEoYDA",connector=proxy)
    await  dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())



