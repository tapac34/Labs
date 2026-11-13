import json

from .analysis import top_error_sources


def make_report(statistics):  # Создаём словарь для отчёта
    return {"total_events": statistics["total_events"], 
            "levels": statistics["levels"], 
            "sources": statistics["sources"], 
            "top_error_sources": top_error_sources(statistics), 
            "first_timestamp": statistics["first"][1], 
            "last_timestamp": statistics["last"][1], 
            "skipped_lines": statistics["skipped_lines"]}


def save_report(report, path):  # Сохраняем отчёт в файл
    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False)
