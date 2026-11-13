import csv
import json

def read_csv(path):  # Читаем CSV
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            yield reader.line_num, row


def read_json(path, skip_invalid=False): # Читаем json
    with open(path, "r", encoding="utf-8") as file:
        line_number = 0
        for line in file:
            line_number += 1
            if line.strip() == "":
                continue

            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                if skip_invalid:
                    yield line_number, None
                    continue
                raise Exception(f"Строка {line_number} не является правильным JSON")

            yield line_number, event


def read_events(path, file_format, skip_invalid=False): # Выбираем что читать
    if file_format == "csv":
        return read_csv(path)

    if file_format == "jsonl":
        return read_json(path, skip_invalid)

    raise Exception("Неподдерживаемый формат")
