from datetime import datetime

Levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
Requared = ["timestamp", "level", "source", "message"]


def parse_timestamp(value): # Проверяем время
    if not isinstance(value, str):
        raise Exception("Timestamp должен быть строкой")

    try:
        return datetime.fromisoformat(value)
    except ValueError:
        raise Exception(f"Неверная временная метка: {value}")


def validate_event(event):  # Проверяем все обязательные элементы события
    if not isinstance(event, dict):
        raise Exception("Событие должно быть объектом")

    for field in Requared:
        if field not in event:
            raise Exception(f"Отсутствует поле {field}")

    if event["level"] not in Levels:
        raise Exception(f"Неверный level: {event['level']}")

    if not isinstance(event["source"], str) or event["source"].strip() == "":
        raise Exception("Source должен быть непустой строкой")

    if not isinstance(event["message"], str):
        raise Exception("Message должен быть строкой")

    event["parsed_timestamp"] = parse_timestamp(event["timestamp"])
    return event
