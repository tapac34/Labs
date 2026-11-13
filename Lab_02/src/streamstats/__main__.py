import argparse
import sys

from .analysis import add_event, create_statistics
from .parsers import read_events
from .report import make_report, save_report


def create_parser():  
    parser = argparse.ArgumentParser()

    parser.add_argument("command")
    parser.add_argument("inputs", nargs="+")
    parser.add_argument("--format", required=True, choices=["csv", "jsonl"])
    parser.add_argument("--output", default="report.json")
    parser.add_argument("--skip-invalid", action="store_true")
    return parser


def analyze_files(inputs, file_format, output, skip_invalid):  # Обрабатываем все файлы
    statistics = create_statistics()

    file_number = 0
    for path in inputs:
        file_number += 1
        try:
            events = read_events(path, file_format, skip_invalid)

            for line_number, event in events:
                if event is None:
                    print(f"WARNING: пропущена строка {line_number} в файле {file_number}", file=sys.stderr,)
                    statistics["skipped_lines"] += 1
                    continue

                try:
                    add_event(statistics, event)
                except Exception as error:
                    if not skip_invalid:
                        raise Exception(f"Ошибка в файле {file_number}, строка {line_number}: {error}")

                    print(
                        f"WARNING: пропущена строка {line_number} в файле {file_number}: {error}",
                        file=sys.stderr,
                    )
                    statistics["skipped_lines"] += 1
        except OSError as error:
            raise Exception(f"Не удалось открыть файл {path}: {error}")
        except Exception as error:
            if "ошибка в файле" in str(error):
                raise
            raise Exception(f"Ошибка в файле {file_number}: {error}")

    save_report(make_report(statistics), output)


def main(argv=None):
    parser = create_parser()
    args = parser.parse_args(argv)

    try:
        if args.command != "analyze":
            raise Exception("Неизвестная команда")

        analyze_files(args.inputs, args.format, args.output, args.skip_invalid)
    except Exception as error:
        print(error, file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
