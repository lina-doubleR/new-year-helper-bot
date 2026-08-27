from aiogram import Bot, Dispatcher, F
import asyncio, random, os
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardRemove, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv

load_dotenv()
token = os.getenv('BOT_TOKEN')

name = 'RRaspisaniieBot'
bot = Bot(token=token, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()

wishes = [
    "Сегодня твой ping к успеху будет ниже 20 мс — всё получится! 🎮",
    "Пусть препод сегодня забудет, что хотел спросить именно тебя 😅",
    "Level up: сегодня ты на шаг ближе к диплому, чем вчера 📈",
    "Пусть сегодня AWP-хедшот удастся с первого раза, а лекция — со второго 🔫",
    "Иди по коридору универа так, будто это подиум Victoria's Secret 👼✨",
    "Пусть алгоритмическая сложность твоих дел сегодня будет O(1) 😄",
    "Уверенность как у топ-модели на shows — вот что тебе нужно на паре сегодня 💅",
    "Пусть твой скролл в тиктоке сегодня закончится сам, а не будильником ⏰",
    "Roll a crit today: удача на твоей стороне, как в любимой книге 🎲📚",
    "Пусть сегодня очередь в столовку будет короче, чем в доте — фарм крипов",
]

def get_main_menu():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='📅 Расписание'), KeyboardButton(text="👨‍🏫 Контакты")],
            [KeyboardButton(text='🔗 Чаты и группы'), KeyboardButton(text='📍 Важные места')],
            [KeyboardButton(text='📬 Ближайшие события'), KeyboardButton(text='🔇 Секретная кнопка')],
            [KeyboardButton(text='❓ Частые вопросы')],
        ],
        resize_keyboard=True
    )
    return keyboard

def get_faq_menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='Где находится деканат?', callback_data='faq_dekanat')],
            [InlineKeyboardButton(text='Как получить студенческий?', callback_data='faq_studak')],
            [InlineKeyboardButton(text='⬅️ Назад в меню', callback_data='back_to_menu')],
        ]
    )
    return keyboard

@dp.callback_query(F.data == 'faq_dekanat')
async def faq_dekanat_handler(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer('''<b>Где находится деканат?</b>
Деканат находится в ГУК, 3 этаж, каб. 305''')

@dp.callback_query(F.data == 'faq_studak')
async def faq_studak_handler(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer('''<b>Как получить студенческий?</b>
Заявку на студенческий необходимо будет подать в ЛКС''')

@dp.callback_query(F.data == 'back_to_menu')
async def back_to_menu_handler(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer('Главное меню:', reply_markup=get_main_menu())

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(f'Привет, {message.from_user.first_name}! Я помогу тебе влиться в учёбу 👜',
                         reply_markup=get_main_menu()
    )

@dp.message()
async def echo_handler(message: Message):
    if message.text == '📅 Расписание':
        await message.answer("""<b>Твоего расписания пока нет!</b> Но когда оно появится, я буду присылать его так: 
    
1. чч:мм-чч:мм <u>Название предмета</u>, Фамилия И.О. преподавателя (корпус, кабинет)
2. чч:мм-чч:мм <u>Название предмета</u> Фамилия И.О. преподавателя (корпус, кабинет)..""")

    elif message.text == '👨‍🏫 Контакты':
        await message.answer("""<b>Вот список некоторых контактов по вопросам заселения:</b>
        
m.s.kurochkina@urfu.ru, Курочкина Марина Сергеевна, Р-219 
e.a.riavkina@urfu.ru, Рявкина Елизавета Алексеевна, Р-108""")

    elif message.text == '🔗 Чаты и группы':
        await message.answer("""<b>Полезные чаты</b>:

💬 <a href='https://t.me/abitirit26'>Чат абитуриентов 2026</a>
📚 <a href='https://t.me/+0iKMGG-dibM0MjNi'>Чат первокурсников ИВТ + АИИ + ИТОИ в TG</a>
👥 <a href='https://vk.ru/iot_irit_2026'>Группа первокурсников в ВК</a>
🏘 <a href='https://vk.ru/housertf'>Поселение ИРИТ-РТФ УрФУ</a>
👩🏼‍💻 <a href='https://vk.ru/irit_rtf'>Союз студентов ИРИТ-РТФ УрФУ</a>
🦾 <a href='https://vk.ru/ural.federal.university'>Главная группа ИРИТ-РТФ УрФУ</a>""")

    elif message.text == '🔇 Секретная кнопка':
        await message.answer(random.choice(wishes))

    elif message.text == '📍 Важные места':
        await message.answer('''<b>Вот самые важные места, о которых нужно знать:</b>
        
1. Главный учебный корус (ГУК) – Мира, 19
2. Гостиница «Новокольцовская» – ул. 100-летия Уральского университета, строение 6/3
3. Паспортный стол для проживающих в общ-тиях №5, 8, 9, 11,13, 15 – ул. Коминтерна, 11
4. Паспортный стол для проживающих в общ-тиях НВК № 1, 2, 4, 5 – ул. 100-летия Уральского университета, 6 к.2''')

    elif message.text == '📬 Ближайшие события':
        await message.answer('''<b>Вот список предстоящих событий месяца:</b>
        
• 24-28 августа – проведение тестирований первокурсников и сбор личных достижений;
• 25 августа – распределение первокурсников по группам;
• 31 августа – проведение трансляции в ВК о начале учебного года;
• 1 сентября – начало учебного года магистрантов; 
• 14 сентября – начало учебного года бакалавров;
• 10-15 сентября – списки рекомендованных к поселению в общежитиях;''')

    elif message.text == '❓ Частые вопросы':
        await message.answer('Открываю меню вопросов..', reply_markup=ReplyKeyboardRemove())
        await message.answer('Выбери вопрос:', reply_markup=get_faq_menu())

async def main():
    await dp.start_polling(bot)

asyncio.run(main())