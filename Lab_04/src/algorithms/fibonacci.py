def check_number(number: int) -> None:  # Проверка входного числа
    if not isinstance(number, int) or isinstance(number, bool) or number < 0:
        raise ValueError("Номер числа Фибоначчи должен быть неотрицательным целым числом")


def fibonacci_iterative(number: int) -> int:  # Итеративное вычисление Фибоначчи
    check_number(number)

    first = 0
    second = 1
    for i in range(number):
        first, second = second, first + second
    return first


def fibonacci_recursive(number: int) -> int:  # Рекурсивное вычисление Фибоначчи
    check_number(number)

    if number <= 1:
        return number
    return fibonacci_recursive(number - 1) + fibonacci_recursive(number - 2)

