from dataclasses import dataclass

from .errors import InvalidEntityError


@dataclass
class Route:
    id: str
    name: str
    category: str
    year: int
    start_point: str
    end_point: str
    distance: float

    def __post_init__(self):  # Проверка маршрута после его создания
        if not isinstance(self.id, str) or self.id.strip() == "":
            raise InvalidEntityError("Неправильная запись id маршрута")

        if not isinstance(self.name, str) or self.name.strip() == "":
            raise InvalidEntityError("Неправильная запись названия маршрута")

        if not isinstance(self.category, str) or self.category.strip() == "":
            raise InvalidEntityError("Неправильная запись категории маршрута")

        if not isinstance(self.year, int) or self.year <= 0:
            raise InvalidEntityError("Год должен быть целым неотрицательным числом")

        if not isinstance(self.start_point, str) or self.start_point.strip() == "":
            raise InvalidEntityError("Неправильная запись начальной точки")

        if not isinstance(self.end_point, str) or self.end_point.strip() == "":
            raise InvalidEntityError("Неправильная запись конечной точки")

        if not isinstance(self.distance, (int, float)) or self.distance <= 0:
            raise InvalidEntityError("Расстояние должно быть положительным числом")
