import random
from .sorting import merge_sort


def check_size(size: int) -> None:  # Проверка размера набора
    if not isinstance(size, int) or isinstance(size, bool) or size < 0:
        raise ValueError("Размер набора должен быть неотрицательным целым числом")


def random_data(size: int, seed: int | None = None) -> list[int]:  # Создание случайного набора
    check_size(size)
    generator = random.Random(seed)
    result = []
    for i in range(size):
        result.append(generator.randint(-1000, 1000))
    return result


def sorted_data(size: int, seed: int | None = None) -> list[int]:  # Создание отсортированного набора
    result = random_data(size, seed)
    return merge_sort(result)


def reversed_data(size: int, seed: int | None = None) -> list[int]:  # Создание обратного набора
    result = sorted_data(size, seed)
    result.reverse()
    return result


def almost_sorted_data(size: int, seed: int | None = None) -> list[int]:  # Создание почти отсортированного набора
    result = sorted_data(size, seed)
    generator = random.Random(seed)
    changes = size // 10
    for i in range(changes):
        first = generator.randrange(size) if size else 0
        second = generator.randrange(size) if size else 0
        if size:
            result[first], result[second] = result[second], result[first]
    return result


def duplicate_data(size: int, seed: int | None = None) -> list[int]:  # Создание набора с большим числом дубликатов
    check_size(size)
    generator = random.Random(seed)
    result = []
    for i in range(size):
        result.append(generator.randint(0, 10))
    return result


