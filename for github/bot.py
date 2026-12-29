from email.mime import message
from unicodedata import name

from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from telebot import TeleBot
from logic import DatabaseManager
from config import TOKEN, DATABASE

bot = TeleBot(TOKEN)
manager = DatabaseManager(DATABASE)
categorys = ['ARCs', 'Items']
arcs = manager.get_all_arcs()
collums_of_arks = ['category', 'description', 'weak points', 'attach type', 'icon', 'armor']
collums_of_items = ['category', 'rarity', 'rarity + category', 'get by name']
columns_of_items = ['category', 'rarity', 'description', 'sell_price', 'weight_kg', 'stack_size', 'icon_url']

def gen_markup(rows):
    markup = ReplyKeyboardMarkup(one_time_keyboard=True)
    markup.row_width = 2
    for row in rows:
        markup.add(KeyboardButton(row))
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Welcome user. This bot kan give you info other ARC raiders. \n Use command /help to see all commands. \n Or use command /get_info to get info about items and ARCs.")

@bot.message_handler(commands=['help'])
def help(message):
    bot.send_message(message.chat.id, "Commands:\n /start - start the bot\n /help - show this help message\n /get_info - get info about items and ARCs")

@bot.message_handler(commands=['get_info'])
def get_items(message):
    global categorys
    markup = gen_markup(categorys)
    bot.send_message(message.chat.id, "Choose an category:", reply_markup=markup)
    bot.register_next_step_handler(message, choose_category)

def choose_category(message):
    global categorys
    category = message.text
    if category not in categorys:
        bot.send_message(message.chat.id, "Invalid category. Please try again.")
        bot.register_next_step_handler(message, choose_category)
        return
    else:
        if category == 'Items':
            global collums_of_items
            markup = gen_markup([row for row in collums_of_items])
            bot.send_message(message.chat.id, "Choose a column:", reply_markup=markup)
            bot.register_next_step_handler(message, choose_column_items)
        elif category == 'ARCs':
            global arcs
            print(arcs)
            print(type(arcs))
            print(type(arcs[0]))
            arcs_names = [arc[0] if isinstance(arc, tuple) else arc for arc in arcs]
            print(arcs_names)
            markup = gen_markup(arcs_names)
            bot.send_message(message.chat.id, "Choose a ARC:", reply_markup=markup)
            bot.register_next_step_handler(message, choose_ark)

def choose_ark(message):
    global collums_of_arks
    markup = gen_markup(collums_of_arks)
    bot.send_message(message.chat.id, "Choose an column:", reply_markup=markup)
    bot.register_next_step_handler(message, choose_collum_of_ark, ARC=message.text)

def choose_collum_of_ark(message, ARC):
    global collums_of_arks
    column = message.text
    if column not in collums_of_arks:
        bot.send_message(message.chat.id, "Invalid column. Please try again.")
        bot.register_next_step_handler(message, choose_category)
        return
    else:
        if column == 'category':
            bot.send_message(message.chat.id, manager.get_value_by_name_column(ARC, 'category')[0])
        elif column == 'description':
            bot.send_message(message.chat.id, manager.get_value_by_name_column(ARC, 'description')[0])
        elif column == 'weak points':
            bot.send_message(message.chat.id, manager.get_value_by_name_column(ARC, 'weak_points')[0])
        elif column == 'attach type':
            bot.send_message(message.chat.id, manager.get_value_by_name_column(ARC, 'attach_type')[0])
        elif column == 'icon':
            bot.send_message(message.chat.id, manager.get_value_by_name_column(ARC, 'icon_url')[0])
        elif column == 'armor':
            armor = manager.get_value_by_name_column(ARC, 'armor')
            print(armor[0])
            bot.send_message(message.chat.id, armor[0])

def choose_column_items(message):
    global collums_of_items
    column = message.text
    if column not in collums_of_items:
        bot.send_message(message.chat.id, "Invalid column. Please try again.")
        bot.register_next_step_handler(message, choose_category)
        return
    else:
        if column == 'rarity':
            markup = gen_markup(manager.get_all_rarities())
            bot.send_message(message.chat.id, "Choose a value:", reply_markup=markup)
            bot.register_next_step_handler(message, choose_value_items_rarity, column)
        elif column == 'category':
            print(manager.get_all_categories())
            markup = gen_markup(manager.get_all_categories())
            bot.send_message(message.chat.id, "Choose a value:", reply_markup=markup)
            bot.register_next_step_handler(message, choose_value_items_category, column)
        elif column == 'rarity + category':
            markup = gen_markup(manager.get_all_rarities())
            bot.send_message(message.chat.id, "Choose a rarity:", reply_markup=markup)
            bot.register_next_step_handler(message, choose_value_items_rarity_category_1)
        elif column == 'get by name':
            bot.send_message(message.chat.id, "Enter the ~name of the item:")
            bot.register_next_step_handler(message, choose_collum_by_items_name)

def choose_collum_by_items_name(message):
    name = message.text
    markup = gen_markup(columns_of_items)
    bot.send_message(message.chat.id, "Enter the name of the column:", reply_markup=markup)
    bot.register_next_step_handler(message, get_column_by_items_name, name)

def get_column_by_items_name(message, name):
    column = message.text
    value = manager.get_value_by_name(name, column)
    manager.get_value_by_name(name, column)
    for i in range(len(value)):
        bot.send_message(message.chat.id, f"The value of {column} for item {manager.get_value_by_name(name, 'name')[i]} is: {value[i]}")
    

def choose_value_items_rarity_category_1(message):
    rarity = message.text
    if rarity not in manager.get_all_rarities():
        bot.send_message(message.chat.id, "Invalid rarity. Please try again.")
        bot.register_next_step_handler(message, choose_category)
        return
    else:
        markup = gen_markup(manager.get_all_categories())
        bot.send_message(message.chat.id, "Choose a category:", reply_markup=markup)
        bot.register_next_step_handler(message, choose_value_items_rarity_category_2, rarity)

def choose_value_items_rarity_category_2(message, rarity):
    category = message.text
    if category not in manager.get_all_categories():
        bot.send_message(message.chat.id, "Invalid category. Please try again.")
        bot.register_next_step_handler(message, choose_category)
        return
    else:
        items = manager.get_items_by_2_collums('rarity', 'category', rarity, category)
        if not items:
            bot.send_message(message.chat.id, "No items found for the selected values.")
        else:
            item_names = [item[0] for item in items]
            bot.send_message(message.chat.id, "Items found:\n" + "\n".join(item_names))

def choose_value_items_category(message, column):
    value = message.text
    items = manager.get_all_items(value, column)
    if not items:
        bot.send_message(message.chat.id, "No items found for the selected value.")
        bot.register_next_step_handler(message, choose_category)
        return
    else:
        item_names = [item[0] for item in items]
        bot.send_message(message.chat.id, "Items found:\n" + "\n".join(item_names))

def choose_value_items_rarity(message, column):
    value = message.text
    items = manager.get_all_items(value, column)
    if not items:
        bot.send_message(message.chat.id, "No items found for the selected value.")
        bot.register_next_step_handler(message, choose_category)
        return
    else:
        item_names = [item[0] for item in items]
        bot.send_message(message.chat.id, "Items found:\n" + "\n".join(item_names))
    
bot.infinity_polling()