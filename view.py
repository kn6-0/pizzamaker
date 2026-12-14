from colorama import Fore, Back, Style

import state


def art():
    lines = [
        r"           \_/             ",
        r"          (* *)           ",
        r"         __)#(__         ",
        r"        ( )...( )(_)         ",
        r"        || |_| ||//         ",
        r"     >==() | | ()/     ",
        r"         _(___)_         ",
        r"        [-]   [-]        ",
    ]

    width = max(len(line) for line in lines)

    block = "\n".join(Back.BLUE + Fore.WHITE + f"  {line.ljust(width)}" + Style.RESET_ALL + '  ' for line in lines)

    print(block)
    print('=' * 10 + ' ' + f'Пиццерия робота v{state.ver}' + ' ' + '=' * 10)


def menu():
    print(Back.BLUE + Fore.WHITE + f'\nМеню:' + Style.RESET_ALL)
    c = 0
    for item in state.menu_dict.items():
        c += 1
        if item[1]["category"] == 0:
            print(Back.CYAN + Fore.BLACK + f'{c} - {item[0]} ........ {item[1]["price"]}₽' + Style.RESET_ALL)
        else:
            print(Back.CYAN + Fore.BLACK + f'{c} - {item[0]} ........ {item[1]["price"]}₽' + Style.RESET_ALL + ' ' + Back.BLACK + Fore.RED + '18+' + Style.RESET_ALL)
    print()