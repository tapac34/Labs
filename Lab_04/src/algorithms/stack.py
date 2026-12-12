class Stack:
    def __init__(self) -> None:  # Создание пустого стека
        self._items = []

    def append(self, value: object) -> None:  # Добавление элемента на вершину
        self._items.append(value)

    def pop(self) -> object:  # Извлечение последнего элемента
        if not self._items:
            raise IndexError("Нельзя извлечь элемент из пустого стека")
        return self._items.pop()

    def peek(self) -> object:  # Просмотр последнего элемента без удаления
        if not self._items:
            raise IndexError("Нельзя посмотреть пустой стек")
        return self._items[-1]

    def __len__(self) -> int:  # Получение количества элементов
        return len(self._items)

    def __bool__(self) -> bool:  # Проверка наличия элементов
        return bool(self._items)
