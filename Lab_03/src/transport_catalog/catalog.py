import json

from .errors import CorruptedFileError, DuplicateIdError, ObjectNotFoundError, UnsupportedFormatError
from .models import Route


class Catalog:
    def __init__(self):  # Создаём пустой каталог
        self._routes = {}

    def add(self, route):  # Добавление маршрута
        if route.id in self._routes:
            raise DuplicateIdError(f"Маршрут с ID {route.id} уже существует")
        self._routes[route.id] = route

    def get(self, route_id):  # Получение маршрута по ID
        if route_id not in self._routes:
            raise ObjectNotFoundError(f"Маршрут с ID {route_id} не найден")
        return self._routes[route_id]

    def remove(self, route_id):  # Удаление маршрута
        if route_id not in self._routes:
            raise ObjectNotFoundError(f"Маршрут с ID {route_id} не найден")
        del self._routes[route_id]

    def find_by_category(self, category):  # Получение маршрута по катагории
        result = []
        for route in self._routes.values():
            if route.category == category:
                result.append(route)
        return result

    def find_by_name(self, query):  # Получение маршрута по названию
        result = []
        for route in self._routes.values():
            if query in route.name:
                result.append(route)
        return result

    def __len__(self):  # Количество маршрутов
        return len(self._routes)

    def __iter__(self):  # Перебор маршрутов
        return iter(self._routes.values())

    def __contains__(self, route_id):  # Проверка наличия ID в каталоге
        return route_id in self._routes

    def save_json(self, path):  # Сохранение каталога в JSON
        routes = []
        for route in self._routes.values():
            routes.append(route.__dict__)

        document = {"format_version": 1, "routes": routes}

        with open(path, "w", encoding="utf-8") as file:
            json.dump(document, file, ensure_ascii=False, indent=2)

    def load_json(self, path):  # Загрузка каталога из JSON
        try:
            with open(path, "r", encoding="utf-8") as file:
                document = json.load(file)
        except (OSError, json.JSONDecodeError) as error:
            raise CorruptedFileError("Не удалось прочитать файл") from error

        if not isinstance(document, dict):
            raise CorruptedFileError("Повреждённый файл")

        if document.get("format_version") != 1:
            raise UnsupportedFormatError("Неподдерживаемая версия формата")

        if not isinstance(document.get("routes"), list):
            raise CorruptedFileError("Поле routes должно быть списком")

        new_catalog = Catalog()

        try:
            for data in document["routes"]:
                if not isinstance(data, dict):
                    raise CorruptedFileError("Маршрут в JSON должен быть объектом")
                new_catalog.add(Route(**data))
        except TypeError as error:
            raise CorruptedFileError("Неверные поля маршрута в JSON") from error

        # Старый каталог меняется только после полной успешной загрузки.
        self._routes = new_catalog._routes
