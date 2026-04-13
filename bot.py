from telebot import TeleBot, types

TOKEN = "8341004823:AAEGtrh7zSXPvPSMLMTNVa_oCJ1IhrXVhbo" bot = TeleBot(TOKEN)

ADMIN_ID = 8404535651 CHANNELS = ["@blackstonesmmpanel", "@blackstoneofficail"]

user_data = {} bots_list = [] rats_list = [] apks_list = []

REF_BONUS = 30

payment_info = "💳 Easypaisa\nName: Qambeer Ali\nNumber: 03268946071\nMin: 100 PKR"

---------------- USER ----------------

def check_user(uid): if uid not in user_data: user_data[uid] = {"balance": 0, "ref": None, "refs": 0}

---------------- FORCE JOIN ----------------

def is_joined(user_id): for ch in CHANNELS: try: member = bot.get_chat_member(ch, user_id) if member.status not in ["member", "administrator", "creator"]: return False except: return False return True

---------------- START ----------------

@bot.message_handler(commands=['start']) def start(message): u = message.chat.id check_user(u)

args = message.text.split()
if len(args) > 1:
    ref = int(args[1])
    if ref != u and user_data[u]['ref'] is None:
        user_data[u]['ref'] = ref
        check_user(ref)
        user_data[ref]['balance'] += REF_BONUS
        user_data[ref]['refs'] += 1

if not is_joined(u):
    markup = types.InlineKeyboardMarkup()
    for ch in CHANNELS:
        markup.add(types.InlineKeyboardButton("🔥 Join Channel", url=f"https://t.me/{ch.replace('@','')}"))
    markup.add(types.InlineKeyboardButton("✅ Joined", callback_data="check"))

    bot.send_message(u, "💎 VIP ACCESS LOCKED 💎\n\nJoin channels to continue", reply_markup=markup)
    return

main_menu(u)

---------------- MAIN MENU ----------------

def main_menu(u): markup = types.ReplyKeyboardMarkup(resize_keyboard=True) markup.row("🤖 Bots", "🦠 Rats") markup.row("📱 APKs", "🎁 Refer") markup.row("💰 Balance", "💸 Deposit") markup.row("📞 Support")

bot.send_message(u, "🔥 WELCOME TO BLACK STONE VIP BOT 🔥\n👑 Developer: @miniboy100", reply_markup=markup)

---------------- REFER ----------------

@bot.message_handler(func=lambda m: m.text == "🎁 Refer") def refer(message): uid = message.chat.id link = f"https://t.me/{bot.get_me().username}?start={uid}" bot.send_message(uid, f"🎁 Your Referral Link:\n{link}\n\nEarn {REF_BONUS} PKR per user")

---------------- CATEGORY SHOW ----------------

def show_items(message, data_list): markup = types.InlineKeyboardMarkup() for i, t in enumerate(data_list): markup.add(types.InlineKeyboardButton(f"{t['name']} - {t['price']}PKR", callback_data=f"item_{id(data_list)}_{i}")) bot.send_message(message.chat.id, "Select:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "🤖 Bots") def bots_show(message): show_items(message, bots_list)

@bot.message_handler(func=lambda m: m.text == "🦠 Rats") def rats_show(message): show_items(message, rats_list)

@bot.message_handler(func=lambda m: m.text == "📱 APKs") def apks_show(message): show_items(message, apks_list)

---------------- CLICK ----------------

@bot.callback_query_handler(func=lambda c: c.data.startswith("item_")) def click(call): uid = call.message.chat.id check_user(uid)

_, list_id, index = call.data.split("_")
index = int(index)

data_list = None
for l in [bots_list, rats_list, apks_list]:
    if str(id(l)) == list_id:
        data_list = l

item = data_list[index]

if item['type'] == "paid":
    if user_data[uid]['balance'] < item['price']:
        bot.send_message(uid, "❌ Low Balance\n\n" + payment_info)
        return
    user_data[uid]['balance'] -= item['price']

if item['content'][0] == "text":
    bot.send_message(uid, item['content'][1])
else:
    bot.send_document(uid, item['content'][1])

---------------- ADMIN ADD ----------------

def add_item(message, data_list): try: name, ttype, price = message.text.split("|") item = {"name": name.strip(), "type": ttype.strip(), "price": int(price.strip()), "content": None} data_list.append(item) bot.send_message(message.chat.id, "Send file/text") bot.register_next_step_handler(message, lambda m: save_content(m, item)) except: bot.send_message(message.chat.id, "Format error")

def save_content(message, item): if message.content_type == "text": item['content'] = ("text", message.text) elif message.content_type == "document": item['content'] = ("file", message.document.file_id) bot.send_message(message.chat.id, "Added ✅")

ADMIN COMMANDS

@bot.message_handler(commands=['adminpanel']) def admin(message): if message.chat.id != ADMIN_ID: return markup = types.ReplyKeyboardMarkup(resize_keyboard=True) markup.row("➕ Add Bot", "➕ Add Rat") markup.row("➕ Add APK", "💰 Add Balance") bot.send_message(message.chat.id, "Admin Panel", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "➕ Add Bot") def addb(m): bot.send_message(m.chat.id, "name|type|price"); bot.register_next_step_handler(m, lambda msg: add_item(msg, bots_list))

@bot.message_handler(func=lambda m: m.text == "➕ Add Rat") def addr(m): bot.send_message(m.chat.id, "name|type|price"); bot.register_next_step_handler(m, lambda msg: add_item(msg, rats_list))

@bot.message_handler(func=lambda m: m.text == "➕ Add APK") def adda(m): bot.send_message(m.chat.id, "name|type|price"); bot.register_next_step_handler(m, lambda msg: add_item(msg, apks_list))

BALANCE

@bot.message_handler(func=lambda m: m.text == "💰 Balance") def bal(m): check_user(m.chat.id) bot.send_message(m.chat.id, f"Balance: {user_data[m.chat.id]['balance']} PKR")

@bot.message_handler(func=lambda m: m.text == "💰 Add Balance") def addbal(m): if m.chat.id != ADMIN_ID: return bot.send_message(m.chat.id, "user_id|amount") bot.register_next_step_handler(m, addbal2)

def addbal2(m): uid, amt = m.text.split("|") uid, amt = int(uid), int(amt) check_user(uid) user_data[uid]['balance'] += amt bot.send_message(m.chat.id, "Done")

DEPOSIT

@bot.message_handler(func=lambda m: m.text == "💸 Deposit") def dep(m): bot.send_message(m.chat.id, payment_info)

SUPPORT

@bot.message_handler(func=lambda m: m.text == "📞 Support") def sup(m): bot.send_message(m.chat.id, "@miniboy100\nWhatsApp:03353578269")

bot.infinity_polling()