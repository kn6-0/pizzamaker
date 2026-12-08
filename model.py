import json

import bcrypt
from colorama import Fore, Back, Style

import state
from dependencies import inst_req


def hash_password(password: str) -> bytes:
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(password.encode('utf-8'), salt)


def check_password(password: str, hashed: bytes) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed)


def load_lines():
    with open(state.history_filename, 'r', encoding='utf-8') as f:
        for history_line in f:
            yield history_line.strip()


def load():
    state.history_filename = 'orders_history.json'
    state.history = {}

    if not state.req:
        inst_req()

    try:
        with open(state.history_filename, 'r', encoding='utf-8') as f:
            state.history = json.load(f)
    except FileNotFoundError:
        with open(state.history_filename, 'w', encoding='utf-8') as f:
            json.dump(state.history, f, ensure_ascii=False, indent=4)
        if state.ADMIN:
            print(Fore.RED + f'[ERROR] Файл истории {state.history_filename} не найден. Создан новый' + Style.RESET_ALL)

    if state.ADMIN:
        state.commands = {
            '1': 'Сделать заказ',
            '2': 'Ознакомиться с меню',
            '3': 'Рестарт',
            '4': 'Сброс',
            '5': 'Обновить данные',
            '6': 'Посмотреть историю заказов',
            '7': 'Очистить историю заказов',
            '8': '!Отключить парсер ошибок!',
            '0': 'Выход'
        }
        print(Fore.BLUE + f'[INFO] Файл истории {state.history_filename} загружен' + Style.RESET_ALL)
    else:
        state.commands = {
            '1': 'Сделать заказ',
            '2': 'Ознакомиться с меню',
            '0': 'Выход'
        }

    state.menu_dict = {
        'Пепперони': {'category': 0, 'price': 350},
        'Маргарита': {'category': 0, 'price': 400},
        'Пицца 4 сыра': {'category': 0, 'price': 600},
        'Гавайская': {'category': 0, 'price': 450},
        'Мясная': {'category': 0, 'price': 500},
        'Вегетарианская': {'category': 0, 'price': 400},
        'Диабло': {'category': 0, 'price': 550},
        'Карбонара': {'category': 0, 'price': 480},
        'Вода 0.5л': {'category': 0, 'price': 70},
        'Кола 0.5л': {'category': 1, 'price': 150},
        'Фанта 0.5л': {'category': 1, 'price': 150},
        'Спрайт 0.5л': {'category': 1, 'price': 150},
        'Сок апельсиновый 0.3л': {'category': 0, 'price': 120},
        'Чай': {'category': 0, 'price': 100},
        'Кофе': {'category': 0, 'price': 150},
        'Картофель фри': {'category': 0, 'price': 150},
        'Наггетсы': {'category': 0, 'price': 200},
        'Сырные палочки': {'category': 0, 'price': 250},
        'Тирамису': {'category': 0, 'price': 300},
        'Чизкейк': {'category': 0, 'price': 280},
    }


def update_history(time='??:??', name='Test', age=24, order=[], bill=0, payed_by=0, **args):
    data = {
        'time': time,
        'name': name,
        'age': age,
        'order': order,
        'bill': bill,
        'payed_by': payed_by,
        'extra_args': args
    }
    state.history[state.order_num] = data

    if state.ADMIN:
        print(Fore.BLUE + f'[INFO] Переменная истории обновлена' + Style.RESET_ALL)

    try:
        with open(state.history_filename, 'w', encoding='utf-8') as f:
            json.dump(state.history, f, ensure_ascii=False, indent=4)
    except FileNotFoundError:
        with open(state.history_filename, 'w', encoding='utf-8') as f:
            json.dump(state.history, f, ensure_ascii=False, indent=4)
        if state.ADMIN:
            print(Fore.RED + f'[ERROR] Файл истории {state.history_filename} не найден. Создан новый' + Style.RESET_ALL)

    if state.ADMIN:
        print(Fore.BLUE + f'[INFO] Файл истории {state.history_filename} обновлен' + Style.RESET_ALL)


def init():
    if not state.req:
        inst_req()

    state.commands = {
        '1': 'Сделать заказ',
        '2': 'Ознакомиться с меню',
        '0': 'Выход'
    }
    state.menu_dict = {
        'Пепперони': {'category': 0, 'price': 350},
        'Маргарита': {'category': 0, 'price': 400},
        'Пицца 4 сыра': {'category': 0, 'price': 600},
        'Гавайская': {'category': 0, 'price': 450},
        'Мясная': {'category': 0, 'price': 500},
        'Вегетарианская': {'category': 0, 'price': 400},
        'Диабло': {'category': 0, 'price': 550},
        'Карбонара': {'category': 0, 'price': 480},
        'Вода 0.5л': {'category': 0, 'price': 70},
        'Кола 0.5л': {'category': 1, 'price': 150},
        'Фанта 0.5л': {'category': 1, 'price': 150},
        'Спрайт 0.5л': {'category': 1, 'price': 150},
        'Сок апельсиновый 0.3л': {'category': 0, 'price': 120},
        'Чай': {'category': 0, 'price': 100},
        'Кофе': {'category': 0, 'price': 150},
        'Картофель фри': {'category': 0, 'price': 150},
        'Наггетсы': {'category': 0, 'price': 200},
        'Сырные палочки': {'category': 0, 'price': 250},
        'Тирамису': {'category': 0, 'price': 300},
        'Чизкейк': {'category': 0, 'price': 280},
    }
    state.password = '1234'
    state.history = {}
    name = ''
    age = 0
    people = 0
    state.ADMIN = False
    state.err_except = True

    try:
        with open(state.history_filename, 'w', encoding='utf-8') as f:
            json.dump(state.history, f, ensure_ascii=False, indent=4)
    except Exception as e:
        if state.ADMIN:
            print(Fore.RED + f'[ERROR] Ошибка при создании файла: {state.history_filename}\n{e}' + Style.RESET_ALL)

    if state.ADMIN:
        print(Fore.BLUE + f'[INFO] Файл {state.history_filename} создан' + Style.RESET_ALL)