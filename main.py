import warnings

warnings.filterwarnings("ignore")

import sys
from datetime import datetime

import state
import dependencies

current_time = datetime.now()

dependencies.inst_req()

import colorama
from colorama import Fore, Back, Style
import bcrypt

colorama.init()

import model
import view
import controller

args = sys.argv[1:]
if '--admin' in args or '-a' in args:
    try:
        idx = args.index('--admin')
    except ValueError:
        idx = args.index('-a')
    if idx + 1 < len(args) and model.check_password(args[idx + 1], state.password):
        state.ADMIN = True
        print(Fore.BLUE + '[INFO] Права администратора получены' + Style.RESET_ALL)
    else:
        print(Fore.RED + '[ERROR] Неверный пароль. Запуск в обычном режиме' + Style.RESET_ALL)

model.load()
view.art()

while True:
    if state.ADMIN and not state.err_except:
        controller.interface()
    else:
        try:
            controller.interface()
        except Exception as e:
            if state.ADMIN:
                print(Fore.RED + f'[ERROR] Произошла неизвестная ошибка: {e}' + Style.RESET_ALL)
            else:
                print(Fore.RED + f'Произошла неизвестная ошибка. {e}' + Style.RESET_ALL)