import os
import sys
import subprocess

import state

from importlib.metadata import version, PackageNotFoundError

def is_installed(package: str):
    try:
        version(package)
        return True
    except PackageNotFoundError:
        return False

def inst_req():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if state.ADMIN:
        print('[INFO] Переход в директорию скрипта')

    if state.ADMIN:
        print('[INFO] Проверка зависимостей...')
    else:
        print('Установка/проверка зависимостей...')
    
    with open('requirements.txt', 'r', encoding='utf-8') as f:
        global req_lines
        reqs = f.read()
        if state.ADMIN:
            print(f'[INFO] Найдены зависимости в requirements.txt:\n{reqs}')

        req_lines = reqs.splitlines()
        for req in req_lines:
            if not is_installed(req):
                if state.ADMIN:
                    print(f'[INFO] Установка зависимостей...')

                try:
                    subprocess.check_call([
                        sys.executable, "-m", "pip", "install",
                        "-r", "requirements.txt",
                        "--quiet", "--disable-pip-version-check"
                    ])
                    import colorama
                    from colorama import Fore, Back, Style
                    import bcrypt

                    colorama.init()
                    if state.ADMIN:
                        print(Fore.BLUE + f'[INFO] Зависимости установлены' + Style.RESET_ALL)
                    state.req = True
                except subprocess.CalledProcessError as e:
                    if state.ADMIN:
                        print(f'[ERROR] Ошибка при установке зависимостей: {e}')
                    else:
                        print(f'Ошибка при установке зависимостей: {e}')
                    print('Попробуйте установить их самостоятельно.\nНапишите в терминал:\n\npip install -r requirements.txt')
                    state.req = False
                    sys.exit()


def uninst_req():
    import colorama
    from colorama import Fore, Style

    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    print(Fore.BLUE + f'[INFO] Переход в директорию скрипта' + Style.RESET_ALL)

    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "uninstall",
            "-r", "requirements.txt",
            "--quiet", "--disable-pip-version-check"
        ])
        print('[INFO] Зависимости удалены')
        state.req = False
    except subprocess.CalledProcessError as e:
        print(f'[ERROR] Ошибка при удалении зависимостей: {e}')
