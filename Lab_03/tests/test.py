import json
import os
import tempfile
import unittest

from src.transport_catalog import Catalog, Route
from src.transport_catalog.errors import CorruptedFileError, DuplicateIdError, InvalidEntityError, ObjectNotFoundError, UnsupportedFormatError


def make_route(route_id="1", name="Москва — Тула", category="Автобус"):
    return Route(route_id, name, category, 2026, "Москва", "Тула", 190.0)


class TestRoute(unittest.TestCase):
    def test_valid_route(self):
        route = make_route()
        self.assertEqual(route.id, "1")
        self.assertEqual(route.start_point, "Москва")

    def test_route_with_empty_id(self):
        with self.assertRaises(InvalidEntityError):
            make_route("")

    def test_route_with_wrong_distance(self):
        with self.assertRaises(InvalidEntityError):
            Route("1", "Маршрут", "Автобус", 2026, "A", "B", 0)


class TestCatalog(unittest.TestCase):
    def test_add_and_get(self):
        catalog = Catalog()
        route = make_route()
        catalog.add(route)
        self.assertIs(catalog.get("1"), route)

    def test_duplicate_id(self):
        catalog = Catalog()
        catalog.add(make_route())
        with self.assertRaises(DuplicateIdError):
            catalog.add(make_route())

    def test_remove(self):
        catalog = Catalog()
        catalog.add(make_route())
        catalog.remove("1")
        self.assertNotIn("1", catalog)

    def test_remove_missing_id(self):
        with self.assertRaises(ObjectNotFoundError):
            Catalog().remove("1")

    def test_find_by_category(self):
        catalog = Catalog()
        catalog.add(make_route("1", category="Автобус"))
        catalog.add(make_route("2", category="Поезд"))
        result = catalog.find_by_category("Автобус")
        self.assertEqual([route.id for route in result], ["1"])

    def test_find_by_name_considers_case(self):
        catalog = Catalog()
        catalog.add(make_route(name="Северный Экспресс"))
        result = catalog.find_by_name("экспресс")
        self.assertEqual(len(result), 0)
        result = catalog.find_by_name("Экспресс")
        self.assertEqual(len(result), 1)

    def test_length_contains_and_order(self):
        catalog = Catalog()
        catalog.add(make_route("1"))
        catalog.add(make_route("2"))
        self.assertEqual(len(catalog), 2)
        self.assertIn("2", catalog)
        self.assertEqual([route.id for route in catalog], ["1", "2"])

    def test_json_round_trip(self):
        catalog = Catalog()
        catalog.add(make_route())

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "catalog.json")
            catalog.save_json(path)
            loaded = Catalog()
            loaded.load_json(path)

        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded.get("1").name, "Москва — Тула")

    def test_corrupted_json_does_not_change_catalog(self):
        catalog = Catalog()
        catalog.add(make_route())

        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "catalog.json")
            with open(path, "w", encoding="utf-8") as file:
                file.write("not json")

            with self.assertRaises(CorruptedFileError):
                catalog.load_json(path)

        self.assertEqual(len(catalog), 1)
        self.assertIn("1", catalog)

    def test_unknown_format_version(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "catalog.json")
            with open(path, "w", encoding="utf-8") as file:
                json.dump({"format_version": 2, "routes": []}, file)

            with self.assertRaises(UnsupportedFormatError):
                Catalog().load_json(path)


if __name__ == "__main__":
    unittest.main()
