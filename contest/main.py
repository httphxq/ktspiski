def create_phone_number(lst: list) -> str:
    """Решение для Задачи 1"""
    result = "("

    result += str(lst[0])
    result += str(lst[1])
    result += str(lst[2])

    result += ") "

    result += str(lst[3])
    result += str(lst[4])
    result += str(lst[5])

    result += "-"

    result += str(lst[6])
    result += str(lst[7])
    result += str(lst[8])
    result += str(lst[9])

    return result


def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    text = text.lower()
    result = ""

    for i in range(len(text)):
        count = 0

        for j in range(len(text)):
            if text[i] == text[j]:
                count += 1

        if count == 1:
            result += "("
        else:
            result += ")"

    return result


def is_valid_walk(walk: list) -> bool:
    """Решение для Задачи 3"""
    if len(walk) != 10:
        return False

    n = 0
    s = 0
    w = 0
    e = 0

    for i in range(len(walk)):
        if walk[i] == 'n':
            n += 1
        elif walk[i] == 's':
            s += 1
        elif walk[i] == 'w':
            w += 1
        elif walk[i] == 'e':
            e += 1

    if n == s and w == e:
        return True
    else:
        return False


def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""
    result = []

    for i in range(len(lst)):
        if lst[i] != 0:
            result.append(lst[i])

    for i in range(len(lst)):
        if lst[i] == 0:
            result.append(lst[i])

    return result


def find_uniq(lst: list):
    """Решение для Задачи 5"""
    for i in range(len(lst)):
        count = 0

        for j in range(len(lst)):
            if lst[i] == lst[j]:
                count += 1

        if count == 1:
            return lst[i]