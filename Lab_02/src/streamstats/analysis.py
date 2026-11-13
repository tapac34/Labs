from .models import Levels, validate_event


def create_statistics():  # Создаём словарь статистики
    return {"total_events": 0, "levels": {level: 0 for level in Levels}, "sources": {}, "errors_by_source": {}, "first": None, "last": None, "skipped_lines": 0,}


def add_event(statistics, event):  # Проверяем событие и добавляем его
    event = validate_event(event)

    statistics["total_events"] += 1

    level = event["level"]
    statistics["levels"][level] += 1

    source = event["source"]
    statistics["sources"][source] = statistics["sources"].get(source, 0) + 1

    if level == "ERROR" or level == "CRITICAL":
        errors = statistics["errors_by_source"]
        errors[source] = errors.get(source, 0) + 1

    # Запоминаем самое раннее и самое позднее время
    if statistics["first"] is None or event["parsed_timestamp"] < statistics["first"][0]:
        statistics["first"] = (event["parsed_timestamp"], event["timestamp"])

    if statistics["last"] is None or event["parsed_timestamp"] > statistics["last"][0]:
        statistics["last"] = (event["parsed_timestamp"], event["timestamp"])


def top_error_sources(statistics):  # Возвращаем пять источников с ошибками
    pairs = list(statistics["errors_by_source"].items())
    pairs.sort(key=lambda item: (-item[1], item[0]))

    result = []
    for source, count in pairs[:5]:
        result.append({"source": source, "count": count})
    return result
