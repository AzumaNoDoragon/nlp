from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from idiomas import geral, pt, en, es

IDIOMAS = {
    "pt": pt,
    "en": en,
    "es": es
}

def multButtons(opc):
    """Cria um InlineKeyboardMarkup a partir de uma lista de opções de botões."""
    keyboard = []

    for text, callback in opc:
        keyboard.append(
            [InlineKeyboardButton(text, callback_data=callback)]
        )

    return InlineKeyboardMarkup(keyboard)

def getLing(context):
    """Recupera o módulo de idioma com base nos dados do usuário."""
    return IDIOMAS.get(context.user_data.get("idioma"), pt)

async def getQuery(update):
    query = update.callback_query
    await query.answer()
    return query

async def send_html(send_func, text, reply_markup=None, **kwargs):
    """Envia uma mensagem com modo de análise HTML."""
    await send_func(
        text,
        parse_mode="HTML",
        reply_markup=reply_markup,
        **kwargs
    )

async def mostrarSelecaoIdioma(message):
    """Exibe o menu de seleção de idioma."""
    await message.reply_text(
        geral.IDIOMA_TEXTO,
        reply_markup=multButtons(geral.IDIOMA_OPCOES)
    )

async def voltarIdioma(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Redefine a seleção de idioma e mostra o menu novamente."""
    query = await getQuery(update)

    context.user_data.pop("idioma", None)

    await query.edit_message_reply_markup(reply_markup=None)

    await mostrarSelecaoIdioma(query.message)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Inicia o bot mostrando a seleção de idioma."""
    await mostrarSelecaoIdioma(update.message)

async def defineIdioma(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Define o idioma do usuário e prossegue para a introdução."""
    query = await getQuery(update)

    idioma = query.data.replace("lang_", "")
    context.user_data["idioma"] = idioma

    await send_html(query.edit_message_text, geral.MENSAGENS[idioma])
    await seApresenta(update, context)
    await mostrarOpcoes(query, context)

async def seApresenta(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Envia a mensagem de introdução do bot no idioma selecionado."""
    ling = getLing(context)

    if update.callback_query:
        await send_html(update.callback_query.message.reply_text, ling.APRESENTACAO)
    else:
        await send_html(update.message.reply_text, ling.APRESENTACAO)

async def mostrarOpcoes(query, context):
    """Exibe as opções do menu principal."""
    ling = getLing(context)

    opcoesEscolha = [
        (ling.ESCOLHAS["deepfake"], "info_deepfake"),
        (ling.ESCOLHAS["fakenews"], "info_fakenews"),
        (ling.ESCOLHAS["letramento"], "info_letramento"),
        (ling.ESCOLHAS["idioma"], "back_lang")
    ]
    
    await send_html(query.message.reply_text, ling.ESCOLHAS["escolha"], multButtons(opcoesEscolha))

async def infoHandler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Lida com solicitações de informações para diferentes tópicos."""
    query = await getQuery(update)
    ling = getLing(context)

    if query.data == "info_deepfake":
        await send_html(query.edit_message_text, ling.DEEPFAKE)
    elif query.data == "info_fakenews":
        await send_html(query.edit_message_text, ling.FAKENEWS)
    elif query.data == "info_letramento":
        await send_html(query.edit_message_text, ling.LETRAMENTO["inicio"])
        await mostrarLetramento(query, context)
        return
    
    await mostrarOpcoes(query, context)

async def voltarMenu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Retorna ao menu principal."""
    query = await getQuery(update)
    
    await query.edit_message_reply_markup(reply_markup=None)

    await mostrarOpcoes(query, context)

async def mostrarLetramento(query, context):
    """Exibe o menu de seleção de critérios de letramento."""
    ling = getLing(context)

    opcoesEscolhaCriterio = [
        (ling.LET_ESCOLHAS["olhos"], "let_olhos"),
        (ling.LET_ESCOLHAS["boca"], "let_boca"),
        (ling.LET_ESCOLHAS["orelhas"], "let_orelhas"),
        (ling.LET_ESCOLHAS["cabelo"], "let_cabelo"),
        (ling.LET_ESCOLHAS["iluminacao"], "let_iluminacao"),
        (ling.LET_ESCOLHAS["fundo"], "let_fundo"),
        (ling.LET_ESCOLHAS["detalhes"], "let_detalhes"),
        (ling.LET_ESCOLHAS["conclusao"], "let_conclusao"),
        (ling.ESCOLHAS["voltar"], "back_menu")
    ]

    await send_html(query.message.reply_text, ling.LETRAMENTO["escolha"], multButtons(opcoesEscolhaCriterio))

async def criterioHandler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Lida com a exibição de informações e imagens dos critérios de letramento."""
    query = await getQuery(update)

    ling = getLing(context)

    criterio = query.data.replace("let_", "")

    bloco = ling.CRITERIOS.get(criterio)

    for texto in bloco["text"]:
        await send_html(query.edit_message_text, texto)
    
    for img_path, legenda in bloco["img"]:
        with open(img_path, "rb") as img:
            await query.message.reply_photo(
                photo=img,
                caption=legenda, 
                parse_mode="HTML"
            )
    
    await mostrarLetramento(query, context)