import warnings

warnings.filterwarnings("ignore")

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