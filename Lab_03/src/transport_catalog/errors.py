class InvalidEntityError(Exception):  # Неправильный маршрут
    pass


class DuplicateIdError(Exception):  # дубликат ID
    pass


class ObjectNotFoundError(Exception):  # Маршрут не найден
    pass


class UnsupportedFormatError(Exception):  # Неподдерживаемая версия формата
    pass


class CorruptedFileError(Exception):  # Повреждённый файл
    pass
