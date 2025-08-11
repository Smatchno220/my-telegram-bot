from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
import asyncio

TOKEN = "8420421342:AAE3ez4Wr6yTUZ3Ke-2WuM6R3leUDcjfDdc"
CHANNEL_ID = "@money13my"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    keyboard = InlineKeyboardBuilder()
    keyboard.button(text="📢 Subscribe - Подпишись", url=f"https://t.me/{CHANNEL_ID[1:]}")
    keyboard.button(text="✅ I subscribed - я подписался", callback_data="check_sub")
    keyboard.adjust(1, 1)  # кнопки в стовпчик

    await message.answer(
        "Перед тим, як писати мені, підпишись на канал 📢",
        reply_markup=keyboard.as_markup()
    )

@dp.callback_query(lambda c: c.data == "check_sub")
async def check_subscription(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    try:
        member = await bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ["member", "creator", "administrator"]:
            await callback.message.answer("Thanks for subscribing! 🎉 You can write to me now.-Спасибо за подписку! 🎉 Можешь писать мне сейчас.")
        else:
            await callback.message.answer("❌ You haven't subscribed yet! - Вы еще не подписались! ")
    except Exception:
        await callback.message.answer("⚠️ Verification error. Make sure the channel is public.- Ошибка проверки. Убедитесь, что канал является публичным.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
