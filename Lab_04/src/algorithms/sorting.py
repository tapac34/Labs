def bubble_sort(numbers: list[int]) -> list[int]:  # Пузырьковая сортировка с созданием нового списка
    if not isinstance(numbers, list):
        raise TypeError("На вход нужно передать список")

    result = list(numbers)
    for i in range(len(result)):
        changed = False
        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                changed = True
        if not changed:
            break
    return result


def merge_sort(numbers: list[int]) -> list[int]:  # Сортировка слиянием с созданием нового списка
    if not isinstance(numbers, list):
        raise TypeError("На вход нужно передать список")

    if len(numbers) <= 1:
        return list(numbers)

    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])
    result = []
    left_position = 0
    right_position = 0

    while left_position < len(left) and right_position < len(right):
        if left[left_position] <= right[right_position]:
            result.append(left[left_position])
            left_position += 1                                  
        else:
            result.append(right[right_position])
            right_position += 1

    while left_position < len(left):
        result.append(left[left_position])
        left_position += 1

    while right_position < len(right):
        result.append(right[right_position])
        right_position += 1

    return result
