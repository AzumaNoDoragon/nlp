from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler

from config import TOKEN
from orquestrador.botFunc import start, defineIdioma, infoHandler, criterioHandler, voltarIdioma, voltarMenu

print("inicializando...")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(voltarIdioma, pattern="^back_lang$"))
app.add_handler(CallbackQueryHandler(voltarMenu, pattern="^back_menu$"))
app.add_handler(CallbackQueryHandler(defineIdioma, pattern="^lang_"))
app.add_handler(CallbackQueryHandler(infoHandler, pattern="^info_"))
app.add_handler(CallbackQueryHandler(criterioHandler, pattern="^let_"))

app.run_polling()