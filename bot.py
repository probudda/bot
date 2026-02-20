import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Токен бота берётся из переменной окружения (так безопаснее)
TOKEN = os.environ.get('7401986682:AAEmPPYoO6i35hRVN56W3pi-TR3Bd3nFAi0')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Создаём кнопку со ссылкой
    button = InlineKeyboardButton(
        text="🔗 Открыть сайт",          # Текст на кнопке
        url="https://example.com"        # Ссылка (обязательно с https://)
    )
    # Можно добавить несколько кнопок в ряд (например, две)
    keyboard = [[button]]  # Если хотите две кнопки в ряд: [[button1, button2]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Нажми кнопку, чтобы перейти по ссылке:",
        reply_markup=reply_markup
    )

def main():
    # Создаём приложение
    app = Application.builder().token(TOKEN).build()

    # Добавляем обработчик команды /start
    app.add_handler(CommandHandler("start", start))

    # Запускаем бота (polling)
    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()