ver = '1.5.1'
ADMIN = False
err_except = True
req = False
password = b'$2b$12$frQwU8Cbr2O6Rq./6a5H4.ic7EJnRhmcX5I5OacpujVtaIJoiUCui'

history_filename = 'orders_history.json'
history = {}
commands_user = {'1': 'Сделать заказ', '2': 'Ознакомиться с меню', '0': 'Выход'}
commands_admin = {
    '1': 'Сделать заказ',
    '2': 'Ознакомиться с меню',
    '3': 'Рестарт',
    '4': 'Сброс',
    '5': 'Обновить данные',
    '6': 'Посмотреть историю заказов',
    '7': 'Очистить историю заказов',
    '8': 'Отключить обработчик ошибок',
    '9': 'Пополнить запасы ингредиентов',
    '10': 'Поменять пароль администратора',
    '0': 'Выход'
}
commands = commands_user.copy()

menu_filename = 'menu.json'
menu_dict = {}

ingredients_filename = 'ingredients.json'
stock = {}
stock_start = {
    "тесто": 50, "соус": 30, "сыр": 40, "помидоры": 25, "грибы": 20,
    "ветчина": 15, "ананасы": 10, "перец": 10, "мясо": 25, "курица": 20,
    "бекон": 15, "лук": 15, "картофель": 40, "вода": 100, "кофе": 5,
    "чай": 5, "сок": 20, "сахар": 10, "молоко": 20, "шоколад": 10,
    "яйца": 10, "мука": 30, "масло": 20
}

name = ''
age = 0
people = 0
order = []
order_num = None
bill = 0
pay_inp = ''
