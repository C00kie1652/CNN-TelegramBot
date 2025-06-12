import telebot
from telebot import types
import os
from dotenv import load_dotenv
from DataBase.DataBase_manager import DataBase

load_dotenv()

TOKEN = os.getenv('TOKEN')

if not TOKEN:
    raise ValueError('API токен не найден! Проверь файл .env')

bot = telebot.TeleBot(TOKEN)

dataBase_manager = DataBase()
dataBase_manager.create_table_users()
dataBase_manager.create_table_blacklist()
dataBase_manager.create_table_admins()


@bot.message_handler(commands=['start'])
def start(message):
    user = message.from_user
    admin_status = ' '
    black_list_status = '-'
    dataBase_manager.save_user(user)
    dataBase_manager.save_black_list(user.id, black_list_status)
    dataBase_manager.save_admin(user.id, admin_status)
    if user.id == 5263841517:
        dataBase_manager.set_admin('+', user.id)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Главное меню🏠')
    markup.add(btn1)
    bot.reply_to(message, f'Привет,{user.first_name}, я помощник для сотрудников СМИ LS штата Saint-Rose',
                 reply_markup=markup)
    print('Ошибка?')


@bot.message_handler(content_types=['text'])
def response(message):
    user = message.from_user
    black_list1 = dataBase_manager.get_black_list(user.id)
    print(black_list1)
    if black_list1[0][0] == '+':
        return
    elif message.text == 'Главное меню🏠':
        print('Главное меню')
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        btn2 = types.KeyboardButton('Как устроиться в СМИ📸')
        btn3 = types.KeyboardButton('Узнать текущий руководящий состав👨🏼‍💻')
        btn4 = types.KeyboardButton('Чем можно занятся в СМИ LS💁🏼‍♂️')
        btn5 = types.KeyboardButton('Админ панель')
        markup.add(btn1, btn2, btn3, btn4, btn5)
        bot.reply_to(message, 'Что вас больше всего интересует❓', reply_markup=markup)
        black_listt = dataBase_manager.get_black_list(user.id)
        print(black_listt)
        if black_listt[0][0] == '+':
            return
    elif message.text == 'Как устроиться в СМИ📸':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        btn2 = types.KeyboardButton('Через форум🖥')
        btn3 = types.KeyboardButton('Через собеседование👨‍🎓')
        markup.add(btn1, btn2, btn3)
        bot.reply_to(message, 'Всего есть 2 способа для устроиства в организацию:\nФорум & Через собеседование'
                              '\nКакой вас инетесует свособ❓', reply_markup=markup)
    elif message.text == 'Через форум🖥':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message,
                     'p.s: Устраиваясь через форум, вы сразу же получите 2 ранг в СМИ\nДля того, чтобы устроиться, вам нужно оставить свою заявку в данном разделе:\n'
                     'https://forum.arizona-rp.com/threads/9731793/', reply_markup=markup)
    elif message.text == 'Через собеседование👨‍🎓':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message, 'Для этого, вам нужно проходить по следующим критериям:\n'
                              '1.Иметь как минимум 3 LVL\n'
                              '2.Иметь медицинскую карту\n'
                              '3.Иметь пакет лицензий\n'
                              '4.Законопослушность 35+\n'
                              '5.Укропозависимость менее 3 пунктов\n', reply_markup=markup)
    elif message.text == 'Узнать текущий руководящий состав👨🏼‍💻':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        leader = 'Jonny_Silverhand'
        zm1 = 'Devid_Acehart'
        zm2 = 'Mikhail_Akrapovich'
        zm3 = 'None'
        zm4 = 'None'
        markup.add(btn1)
        bot.reply_to(message, 'Руководящий состав СМИ ЛС:\n'
                              f'Директор - {leader}\n'
                              f'Заместитель 1 - {zm1}\n'
                              f'Заместитель 2 - {zm2}\n'
                              f'Заместитель 3 - {zm3}\n'
                              f'Заместитель 4 - {zm4}\n', reply_markup=markup)
    elif message.text == 'Чем можно занятся в СМИ LS💁🏼‍♂️':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        btn2 = types.KeyboardButton('Основные занятия')
        btn3 = types.KeyboardButton('Премиальный способы заработка💰')
        markup.add(btn1, btn2, btn3)
        bot.reply_to(message, 'Какой тип занятий вас интересует❓', reply_markup=markup)
    elif message.text == 'Основные занятия':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        btn2 = types.KeyboardButton('Редактирование обьявлений✉️')
        btn3 = types.KeyboardButton('Проведение эфиров🎙')
        btn4 = types.KeyboardButton('Печать газет🖨')
        btn5 = types.KeyboardButton('Написание новостей🎥')
        btn6 = types.KeyboardButton('👨🏻‍🚒Системное ГРП👨🏻‍✈️')
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
        bot.reply_to(message, 'Выберете занятие', reply_markup=markup)
    elif message.text == 'Редактирование обьявлений✉️':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message,
                     'Перед тем, как начать редактировать обьявления, ознакомьтесь с ПРО(правила редактирования обьявлений) в данном разделе:\n'
                     'https://forum.arizona-rp.com/threads/7030750/#post-39148437', reply_markup=markup)
    elif message.text == 'Проведение эфиров🎙':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message, 'Перед тем, как начать проводить эфир, ознакомьтесь с:\n'
                              '1.ППЭ(правила проведения эфиров) в данном разделе:\n'
                              'https://forum.arizona-rp.com/threads/7030750/#post-39148473\n'
                              '2.ППА(правила проведения аудио-эфиров) в данном разделе:\n'
                              'https://forum.arizona-rp.com/threads/7030750/#post-39148517', reply_markup=markup)
    elif message.text == 'Печать газет🖨':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message,
                     'Перед тем, как начать написать газету, ознакомьтесь с ППГ(правила печати газет) в данном разделе:\n'
                     'https://forum.arizona-rp.com/threads/7030750/#post-39148493', reply_markup=markup)
    elif message.text == 'Написание новостей🎥':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message, 'Написать свою новость можно в данном разделе:\n'
                              'https://forum.arizona-rp.com/forums/1536/', reply_markup=markup)
    elif message.text == '👨🏻‍🚒Системное ГРП👨🏻‍✈️':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message, 'ГРП проходят каждую среду и субботу в 17.30. Всего есть 3 роли:\n'
                              '1.Фотографирование местности\n'
                              '2.Проведение эфира\n'
                              '3.Патрулирование местности на вертолете', reply_markup=markup)
    elif message.text == 'Премиальный способы заработка💰':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message, 'Отдельные премиальные задания можно найти в данном отделе:\n'
                              'https://forum.arizona-rp.com/threads/4823873/\n'
                              'Также в СМИ LS есть отдел военной кориспонденции(ОВК). Каждое воскресенье вы можете оставить отчет, за который вы получите денежное вознаграждение💎💎',
                     reply_markup=markup)
    elif message.text == 'Спонсорство💲':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Главное меню🏠')
        markup.add(btn1)
        bot.reply_to(message,
                     'Ты действительно решил проспонсировать? Спасибо тебе❤️\nВот карта: 2200 7009 8747 1629\nСвязь с разработчиком: @C0Ock1e',
                     reply_markup=markup)
        bot.send_message(message.chat.id, 'Обычный текст `Копируемый текст`', parse_mode="MARKDOWN")
    elif message.text == 'Админ панель':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        admin_statuss = dataBase_manager.get_admin_status(user.id)
        if admin_statuss[0][0] == '+':
            btn1 = types.KeyboardButton('Главное меню🏠')
            btn2 = types.KeyboardButton('Забанить пользователя❌')
            btn3 = types.KeyboardButton('Разблокировать пользователя✅')
            markup.add(btn1, btn2, btn3)
            bot.reply_to(message, 'Выберете действие', reply_markup=markup)
        else:
            bot.reply_to(message, 'У вас нету доступа. Для этого вы можете связаться с @C0Ock1e', reply_markup=markup)
    elif message.text == 'Забанить пользователя❌':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.reply_to(message, 'Введите id пользователя через "%"', reply_markup=markup)
    elif message.text.startswith('%'):
        name = message.text[1:]
        if len(name) < 5:
            bot.send_message(message.chat.id, "ID слишком короткий❌")
            return
        dataBase_manager.give_black_list('+', name)
        bot.send_message(message.chat.id, 'Пользователь успешно забанен✅')
    elif message.text == 'Разблокировать пользователя✅':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.reply_to(message, 'Введите id пользователя через "#"', reply_markup=markup)
    elif message.text.startswith('#'):
        name = message.text[1:]
        if len(name) < 5:
            bot.send_message(message.chat.id, "ID слишком короткий❌")
            return
        dataBase_manager.give_black_list('-', name)
        bot.send_message(message.chat.id, 'Пользователь успешно разбанен✅')


bot.polling()
