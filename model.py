import sys
import json
import bcrypt
from colorama import Fore, Back, Style
import state
from dependencies import req_lines, is_installed, inst_req

def hash_password(password: str) -> bytes:
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(password.encode('utf-8'), salt)

def check_password(password: str, hashed: bytes) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed)

def load_lines():
    with open(state.history_filename, 'r', encoding='utf-8') as f:
        for history_line in f:
            yield history_line.strip()

def load_menu():
    with open(state.menu_filename, 'r', encoding='utf-8') as f:
        state.menu_dict = json.load(f)
    if state.ADMIN:
        print(Fore.BLUE + f'[INFO] Файл меню {state.menu_filename} загружен' + Style.RESET_ALL)

def load_stock():
    try:
        with open(state.ingredients_filename, 'r', encoding='utf-8') as f:
            state.stock = json.load(f)
    except FileNotFoundError:
        state.stock = state.stock_start.copy()
        with open(state.ingredients_filename, 'w', encoding='utf-8') as f:
            json.dump(state.stock, f, ensure_ascii=False, indent=4)
    if state.ADMIN:
        print(Fore.BLUE + f'[INFO] Файл склада {state.ingredients_filename} загружен' + Style.RESET_ALL)


def save_stock():
    with open(state.ingredients_filename, 'w', encoding='utf-8') as f:
        json.dump(state.stock, f, ensure_ascii=False, indent=4)


def check_order(order):
    need = {}
    for item in order:
        for ing, amount in state.menu_dict[item['name']]['ingredients'].items():
            need[ing] = need.get(ing, 0) + amount * item['quantity']
    for ing, amount in need.items():
        if state.stock.get(ing, 0) < amount:
            return ing, amount, state.stock.get(ing, 0)
    return None


def consume_order(order):
    for item in order:
        for ing, amount in state.menu_dict[item['name']]['ingredients'].items():
            state.stock[ing] = round(state.stock.get(ing, 0) - amount * item['quantity'], 3)
    save_stock()        

def load():
    state.history_filename = 'orders_history.json'
    state.history = {}
    for req in req_lines:
        if not is_installed(req):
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
        state.commands = state.commands_admin.copy()
        print(Fore.BLUE + f'[INFO] Файл истории {state.history_filename} загружен' + Style.RESET_ALL)
    else:
        state.commands = state.commands_user.copy()
    try:
        load_menu()
    except FileNotFoundError:
        state.menu_dict = {}
        if state.ADMIN:
            print(Fore.RED + f'[ERROR] Файл меню {state.menu_filename} не найден' + Style.RESET_ALL)
        else:
            print('Файл меню не найден')

    try:
        load_stock()
    except FileNotFoundError:
        state.stock = state.stock_start.copy()
        save_stock()
        load_stock()
        if state.ADMIN:
            print(Fore.RED + f'[ERROR] Файл склада {state.menu_filename} не найден' + Style.RESET_ALL)
        else:
            print('Файл склада не найден')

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
    state.history[str(state.order_num)] = data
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
    state.commands = state.commands_user.copy()
    load_menu()
    state.stock = state.stock_start.copy()
    save_stock()
    load_stock()

    state.password = b'$2b$12$frQwU8Cbr2O6Rq./6a5H4.ic7EJnRhmcX5I5OacpujVtaIJoiUCui'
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
