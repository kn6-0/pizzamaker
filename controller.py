import json
import sys
import time
import asyncio
from datetime import datetime
from colorama import Fore, Back, Style
import model
import state
import view

def interface():
    print('Выберите действие из перечисленных (напишите соответсвующее число):')
    for c in range(len(state.commands.items())):
        print(f'{c} - {state.commands[str(c)]}')
    try:
        inp = str(input('>>> '))
    except KeyboardInterrupt:
        inp = '0'
    if inp == '1':
        print('Пожалуйста, представьтесь')
        state.name = input('>>> ')
        print(f'Приятно познакомиться, {state.name}. Какой ваш возраст?')
        while True:
            try:
                state.age = int(input('>>> '))
                if state.age < 0:
                    raise
                break
            except:
                if state.ADMIN:
                    print(Fore.RED + '[ERROR] Введите положительное целое число!' + Style.RESET_ALL)
                else:
                    print('Введите положительное целое число!')
        if state.age < 6:
            print('Извините, но вы еще не можете совершать покупки в силу своего возраста')
            return
        if state.age > 150:
            print('Извините, но ваш возраст не соответствует нашим условиям')
            return
        print('Вы заказываете только для себя? (Y/n)')
        try:
            alone_inp = input('>>> ').strip().lower()
        except KeyboardInterrupt:
            alone_inp = 'y'
        if alone_inp.lower() in ('y', 'yes', 'да', ''):
            state.people = 1
            print('Отлично, заказ для одного человека.')
        else:
            print('На сколько человек вы заказываете?')
            while True:
                try:
                    state.people = int(input('>>> '))
                    if state.people < 1:
                        raise ValueError
                    break
                except:
                    if state.ADMIN:
                        print(Fore.RED + '[ERROR] Введите целое число больше 0!' + Style.RESET_ALL)
                    else:
                        print('Введите целое число больше 0!')
        state.order = []
        state.bill = 0
        menu_items = list(state.menu_dict.items())
        view.menu()
        print(f'{len(menu_items) + 1} - Завершить выбор и перейти к оплате')
        while True:
            print(Fore.YELLOW + f'Текущая сумма: {state.bill}₽' + Style.RESET_ALL)
            try:
                choice = input('Выберите номер позиции: ').strip()
                if menu_items[int(choice) - 1][1]["category"] == 1 and state.age < 18:
                    print('Так как вы несовершеннолетний, вы не можете заказать эту позицию.')
                    continue
            except:
                choice = str(len(menu_items) + 1)
            if choice == str(len(menu_items) + 1):
                break
            try:
                idx = int(choice) - 1
                if idx < 0 or idx >= len(menu_items):
                    raise ValueError
            except:
                if state.ADMIN:
                    print(Fore.RED + '[ERROR] Неверный номер позиции' + Style.RESET_ALL)
                else:
                    print('Неверный номер позиции')
                continue
            item_name = menu_items[idx][0]
            item_price = menu_items[idx][1]['price']
            print(f'Сколько порций "{item_name}" добавить?')
            while True:
                try:
                    qty = int(input('>>> '))
                    if qty < 1:
                        raise ValueError
                    break
                except:
                    if state.ADMIN:
                        print(Fore.RED + '[ERROR] Введите целое число больше 0!' + Style.RESET_ALL)
                    else:
                        print('Введите целое число больше 0!')
            found = False
            for o in state.order:
                if o['name'] == item_name:
                    o['quantity'] += qty
                    found = True
                    break
            if not found:
                state.order.append({'name': item_name, 'price': item_price, 'quantity': qty})
            state.bill += item_price * qty
            print(Fore.GREEN + f'Добавлено: {item_name} x{qty}. Сумма: {state.bill}₽' + Style.RESET_ALL)
        if not state.order:
            if state.ADMIN:
                print(Fore.YELLOW + '[WARN] Вы не выбрали ни одной позиции. Заказ отменён' + Style.RESET_ALL)
            else:
                print(Fore.YELLOW + 'Вы не выбрали ни одной позиции. Заказ отменён' + Style.RESET_ALL)
            return
        missing = model.check_order(state.order)
        if missing is not None:
            ing, need, have = missing
            if state.ADMIN:
                print(Fore.RED + f'[ERROR] Недостаточно ингредиента: {ing} (нужно {need}, есть {have})' + Style.RESET_ALL)
            else:
                print(Fore.RED + f'К сожалению, не хватает ингредиента: {ing}' + Style.RESET_ALL)
            return
        print(f'\nСумма к оплате: {state.bill}₽')
        print('Выберите способ оплаты: 1 - наличные, 2 - банковская карта')
        while True:
            try:
                state.pay_inp = input('>>> ').strip()
            except KeyboardInterrupt:
                state.pay_inp = '1'
            if state.pay_inp == '1':
                while True:
                    print('Заплатите сумму чека:')
                    try:
                        payed = int(input('>>> '))
                        if payed == state.bill:
                            print(Fore.GREEN + 'Оплата наличными принята. Спасибо!' + Style.RESET_ALL)
                            break
                        elif payed > state.bill:
                            print(Fore.GREEN + f'Оплата наличными принята. Спасибо! Ваша сдача: {payed - state.bill}₽' + Style.RESET_ALL)
                            break
                        else:
                            print('Недостаточно средств!')
                    except:
                        if state.ADMIN:
                            print(Fore.RED + '[ERROR] Введите целое число!' + Style.RESET_ALL)
                        else:
                            print('Введите целое число!')
                break
            elif state.pay_inp == '2':
                print(Fore.GREEN + 'Оплата банковской картой принята. Спасибо!' + Style.RESET_ALL)
                break
            else:
                if state.ADMIN:
                    print(Fore.RED + '[ERROR] Введите 1 или 2' + Style.RESET_ALL)
                else:
                    print('Введите 1 или 2')
        model.consume_order(state.order)
        try:
            if int(list(state.history.keys())[-1]) + 1 < 9999:
                state.order_num = int(list(state.history.keys())[-1]) + 1
            else:
                state.order_num = 1
        except:
            state.order_num = 1
        order_time = str(datetime.now())
        model.update_history(
            time=order_time,
            name=state.name,
            age=state.age,
            order=state.order,
            bill=state.bill,
            payed_by=state.pay_inp
        )
        if state.ADMIN:
            print(Fore.GREEN + f'[ORDER] Заказ на имя {state.name} ({state.age} лет, на {state.people} чел.) оформлен. Сумма чека: {state.bill}₽, номер заказа - {state.order_num}' + Style.RESET_ALL)
        else:
            print(Fore.GREEN + f'Заказ на имя {state.name} ({state.age} лет, на {state.people} чел.) оформлен. Сумма чека: {state.bill}₽, номер заказа - {state.order_num}' + Style.RESET_ALL)
        print(f'Ожидайте, ваш заказ (№{state.order_num}) готовится...')

        async def cook_one(name, cook_time):
            await asyncio.sleep(cook_time)
            if state.ADMIN:
                print(Fore.GREEN + f'[ORDER] Позиция {name} готова' + Style.RESET_ALL)
            else:
                print(Fore.GREEN + f'Позиция {name} готова' + Style.RESET_ALL)

        async def cook_all(items):
            tasks = []
            for item in items:
                cook_time = state.menu_dict[item['name']]['cook_time']
                for _ in range(item['quantity']):
                    tasks.append((item['name'], cook_time))
            for i in range(0, len(tasks), 5):
                batch = tasks[i:i + 5]
                await asyncio.gather(*(cook_one(name, cook_time) for name, cook_time in batch))

        try:
            asyncio.run(cook_all(state.order))
        except:
            pass
        print(Fore.GREEN + f'\nЗаказ №{state.order_num} готов! Ваши позиции:' + Style.RESET_ALL)
        for o in state.order:
            print(Fore.GREEN + f'  {o["name"]} x{o["quantity"]} — {o["price"] * o["quantity"]}₽' + Style.RESET_ALL)
        print(Fore.GREEN + f'Итого: {state.bill}₽. Приятного аппетита, {state.name}!' + Style.RESET_ALL)
    elif inp == '2':
        view.menu()
    elif inp == '3' and state.ADMIN:
        print(Fore.BLUE + '[INFO] Перезапуск...' + Style.RESET_ALL)
        model.load()
        view.art()
    elif inp == '4' and state.ADMIN:
        print(Fore.YELLOW + '[WARN] Вы точно хотите сбросить всё? (Y/n)' + Style.RESET_ALL)
        inp2 = input('>>> ')
        if inp2.lower() in ('y', 'yes', 'да'):
            print(Fore.BLUE + '[INFO] Сброс данных...' + Style.RESET_ALL)
            model.init()
    elif inp == '5' and state.ADMIN:
        print(Fore.BLUE + '[INFO] Обновление данных...' + Style.RESET_ALL)
        model.load()
    elif inp == '6' and state.ADMIN:
        if state.history == {}:
            print(Fore.BLUE + '[INFO] История заказов пуста' + Style.RESET_ALL)
        else:
            order_numbers = []
            for key in state.history.keys():
                order_numbers.append(int(key))
            for i in range(len(order_numbers)):
                for j in range(i + 1, len(order_numbers)):
                    if order_numbers[i] < order_numbers[j]:
                        temp = order_numbers[i]
                        order_numbers[i] = order_numbers[j]
                        order_numbers[j] = temp
            order_numbers.reverse()
            total_orders = len(order_numbers)
            total_pages = total_orders // 5
            if total_orders % 5 != 0:
                total_pages += 1
            current_page = 1
            while True:
                print(Back.BLUE + Fore.WHITE + f'\nИстория заказов (страница {current_page}/{total_pages}):' + Style.RESET_ALL)
                start_index = total_pages - (current_page - 1) * 5
                end_index = start_index + 5
                if end_index > total_orders:
                    end_index = total_orders
                for i in range(start_index, end_index):
                    num = str(order_numbers[i])
                    data = state.history[num]
                    print(f'Заказ №{num}')
                    print(f'  Время: {data.get("time", "??:??")}')
                    print(f'  Имя: {data.get("name", "??")}, возраст: {data.get("age", "??")}')
                    print(f'  Позиции:')
                    for item in data.get('order', []):
                        state.name = item.get("name", "??")
                        qty = item.get("quantity", 1)
                        price = item.get("price", 0)
                        print(f'    - {state.name} x{qty} — {price * qty}₽')
                    print(f'  Сумма чека: {data.get("bill", 0)}₽')
                    print()
                print(Fore.YELLOW + 'Навигация:' + Style.RESET_ALL)
                if current_page < total_pages:
                    print('1 - Следующая страница')
                if current_page > 1:
                    print('2 - Предыдущая страница')
                print('0 - Вернуться в меню')
                try:
                    nav_inp = input('>>> ').strip()
                except KeyboardInterrupt:
                    break
                if nav_inp == '0':
                    break
                elif nav_inp == '1' and current_page < total_pages:
                    current_page += 1
                elif nav_inp == '2' and current_page > 1:
                    current_page -= 1
                else:
                    if nav_inp not in ['0', '1', '2']:
                        print(Fore.RED + '[ERROR] Неверный выбор' + Style.RESET_ALL)
            print()
    elif inp == '7' and state.ADMIN:
        print(Fore.YELLOW + '[WARN] Вы точно хотите очистить историю заказов? (Y/n)' + Style.RESET_ALL)
        try:
            inp2 = input('>>> ')
        except KeyboardInterrupt:
            pass
        if inp2.lower() in ('y', 'yes', 'да'):
            state.history = {}
            print(Fore.BLUE + f'[INFO] Переменная истории очищена' + Style.RESET_ALL)
        try:
            with open(state.history_filename, 'w', encoding='utf-8') as f:
                json.dump(state.history, f, ensure_ascii=False, indent=4)
            print(Fore.BLUE + f'[INFO] Файл {state.history_filename} очищен' + Style.RESET_ALL)
        except Exception as e:
            print(Fore.RED + f'[ERROR] Ошибка при очистке файла: {state.history_filename}\n{e}' + Style.RESET_ALL)
    elif inp == '0':
        if state.ADMIN:
            print(Fore.YELLOW + '[WARN] Вы точно хотите выйти? (Y/n)' + Style.RESET_ALL)
            try:
                inp2 = input('>>> ')
            except KeyboardInterrupt:
                print(Fore.BLUE + '[INFO] Завершение работы файла...' + Style.RESET_ALL)
                sys.exit()
            if inp2.lower() in ('y', 'yes', 'да'):
                print(Fore.BLUE + '[INFO] Завершение работы файла...' + Style.RESET_ALL)
                sys.exit()
        else:
            print('Вы точно хотите выйти? (Y/n)')
            try:
                inp2 = input('>>> ')
            except KeyboardInterrupt:
                print('До свидания!')
                sys.exit()
            if inp2.lower() in ('y', 'yes', 'да'):
                print('До свидания!')
                sys.exit()
    elif inp == '8' and state.ADMIN:
        print(Fore.YELLOW + '[WARN] Вы точно хотите отключить обработчик ошибок? (Y/n)' + Style.RESET_ALL)
        print(Fore.YELLOW + '[WARN] Из-за этого скрипт может вылететь с ошибкой!' + Style.RESET_ALL)
        try:
            inp2 = input('>>> ')
        except KeyboardInterrupt:
            pass
        if inp2.lower() in ('y', 'yes', 'да'):
            state.err_except = False
            print(Fore.BLUE + '[INFO] Обработчик ошибок отключен' + Style.RESET_ALL)
    elif inp == '9' and state.ADMIN:
        print(Fore.YELLOW + '[WARN] Вы точно хотите пополнить запасы ингредиентов склада? (Y/n)' + Style.RESET_ALL)
        try:
            inp2 = input('>>> ')
        except KeyboardInterrupt:
            inp2 = 'n'
        if inp2.lower() in ('y', 'yes', 'да'):
            state.stock = state.stock_start.copy()
            model.save_stock()
            print(Fore.BLUE + '[INFO] Запасы ингредиентов склада пополнены' + Style.RESET_ALL)
    elif inp == '10' and state.ADMIN:
        print('Введите новый пароль:')
        try:
            new_pass = input('>>> ')
        except KeyboardInterrupt:
            print(Fore.BLUE + '[INFO] Смена пароля отменена' + Style.RESET_ALL)
            new_pass = None
        if new_pass is not None:
            if new_pass.replace(' ', '') == '':
                print(Fore.RED + '[ERROR] Пароль не может быть пустым' + Style.RESET_ALL)
            else:
                state.password = model.hash_password(new_pass)
                print(Fore.BLUE + '[INFO] Пароль администратора изменён' + Style.RESET_ALL)
    elif inp == '/admin' or inp == '/adm':
        if state.ADMIN:
            print(Fore.BLUE + '[INFO] Выход из режима администратора...' + Style.RESET_ALL)
            state.commands = state.commands_user.copy()
            state.ADMIN = False
        else:
            inp2 = str(input('Введите пароль: '))
            if model.check_password(inp2, state.password):
                state.ADMIN = True
                print(Fore.BLUE + '[INFO] Права администратора получены' + Style.RESET_ALL)
                state.commands = state.commands_admin.copy()
            else:
                print('Неверный пароль')
    elif inp == '/error' and state.ADMIN or inp == '/err' and state.ADMIN:
        print(Fore.YELLOW + '[WARN] Вы точно хотите искусственно поднять ошибку? (Y/n)' + Style.RESET_ALL)
        class AdminError(Exception):
            pass
        try:
            inp2 = input('>>> ')
        except KeyboardInterrupt:
            pass
        if inp2.lower() in ('y', 'yes', 'да'):
            raise AdminError(f'\n{58 * "*"}\nЭта ошибка вызвана админом, это не баг в коде.\nПерезапустите скрипт, если эта ошибка помешала его работе.\n{58 * "*"}')
    elif inp.replace(' ', '') == '':
        pass
    else:
        if state.ADMIN:
            print(Fore.RED + '[ERROR] Неизвестная команда' + Style.RESET_ALL)
        else:
            print(Fore.RED + 'Неизвестная команда' + Style.RESET_ALL)
