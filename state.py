ver = '1.4.2'
ADMIN = True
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
    '0': 'Выход'
}
commands = commands_user.copy()

menu_dict = {}
name = ''
age = 0
people = 0
order = []
order_num = None
bill = 0
pay_inp = ''
