import re
from itertools import product

TRANSLIT_MAP = {
    'а': ['a'], 'б': ['b'], 'в': ['v', 'w'], 'г': ['g'], 'д': ['d'],
    'е': ['e', 'ye'], 'ё': ['e', 'yo'], 'ж': ['zh', 'j'], 'з': ['z'],
    'и': ['i'], 'й': ['y', 'i', 'j'], 'к': ['k', 'c'], 'л': ['l'],
    'м': ['m'], 'н': ['n'], 'о': ['o'], 'п': ['p'], 'р': ['r'],
    'с': ['s', 'c'], 'т': ['t'], 'у': ['u'], 'ф': ['f'], 'х': ['kh', 'h', 'x'],
    'ц': ['ts', 'c'], 'ч': ['ch'], 'ш': ['sh'], 'щ': ['shch', 'sch'],
    'ъ': [''], 'ы': ['y', 'i'], 'ь': [''], 'э': ['e'],
    'ю': ['yu', 'iu', 'u'], 'я': ['ya', 'ia']
}

def has_cyrillic(text: str) -> bool:
    return bool(re.search('[а-яА-ЯёЁ]', text))

def generate_transliterations(username: str, limit: int = 5):
    '''generates a list of possible latin nicknames from a cyrillic one'''
    if not has_cyrillic(username):
        return [username]

    basic = ''.join(TRANSLIT_MAP.get(ch, [ch])[0] for ch in username.lower())
    variants = {basic}
    variants.add(username.lower())

    char_options = [TRANSLIT_MAP.get(ch, [ch]) for ch in username.lower()]
    for combo in product(*char_options):
        variants.add(''.join(combo))
        if len(variants) >= limit:
            break

    return list(variants)