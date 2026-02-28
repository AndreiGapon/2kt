def create_phone_number(lst: list) -> str:
    number = f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"
    return number

def duplicate_encode(text: str) -> str:
    text_lower = text.lower()
    result = ""
    for char in text:
        if text_lower.count(char.lower()) > 1:
            result += ")"
        else:
            result += "("
    return result

def is_valid_walk(walk: list) -> bool:
    if len(walk) != 10:
        return False
    x = y = 0
    for position in walk:
        match position:
            case 'n':
                y += 1
            case 's':
                y -= 1
            case 'e':
                x += 1
            case 'w':
                x -= 1

    return x == 0 and y == 0

def move_zeros(lst: list) -> list:
    list = []
    zero = 0
    for num in lst:
        if num == 0:
            zero += 1
        else:
            list.append(num)
    for i in range(zero):
        list.append(0)
    return list


def find_uniq(lst: list):
    for number in lst:
        if lst.count(number) == 1:
            return number