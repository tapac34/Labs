import unittest

from src.algorithms.fibonacci import fibonacci_iterative, fibonacci_recursive
from src.algorithms.generators import almost_sorted_data, duplicate_data, random_data, reversed_data, sorted_data
from src.algorithms.sorting import bubble_sort, merge_sort
from src.algorithms.stack import Stack


class TestFibonacci(unittest.TestCase):
    def test_iterative_fibonacci(self):
        self.assertEqual(fibonacci_iterative(10), 55)

    def test_recursive_fibonacci(self):
        self.assertEqual(fibonacci_recursive(10), 55)

    def test_fibonacci_invalid_input(self):
        with self.assertRaises(ValueError):
            fibonacci_recursive(-1)


class TestSorting(unittest.TestCase):
    def test_bubble_sort(self):
        self.assertEqual(bubble_sort([3, -1, 2, 2]), [-1, 2, 2, 3])

    def test_merge_sort(self):
        self.assertEqual(merge_sort([3, -1, 2, 2]), [-1, 2, 2, 3])

    def test_sorting_does_not_change_input(self):
        numbers = [3, 1, 2]
        bubble_sort(numbers)
        merge_sort(numbers)
        self.assertEqual(numbers, [3, 1, 2])

    def test_sorting_empty_list(self):
        self.assertEqual(bubble_sort([]), [])
        self.assertEqual(merge_sort([]), [])


class TestStack(unittest.TestCase):
    def test_stack_operations(self):
        stack = Stack()
        stack.append("first")
        stack.append("second")
        self.assertEqual(stack.peek(), "second")
        self.assertEqual(stack.pop(), "second")
        self.assertEqual(len(stack), 1)

    def test_empty_stack(self):
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.pop()
        with self.assertRaises(IndexError):
            stack.peek()

    def test_stack_bool(self):
        stack = Stack()
        self.assertFalse(stack)
        stack.append(1)
        self.assertTrue(stack)


class TestGenerators(unittest.TestCase):
    def test_random_generator_seed(self):
        self.assertEqual(random_data(5, seed=10), random_data(5, seed=10))

    def test_other_generators(self):
        self.assertEqual(sorted_data(5, seed=1), sorted(sorted_data(5, seed=1)))
        self.assertEqual(reversed_data(5, seed=1), sorted(reversed_data(5, seed=1), reverse=True))
        self.assertEqual(len(almost_sorted_data(5, seed=1)), 5)
        self.assertEqual(len(duplicate_data(5, seed=1)), 5)


if __name__ == "__main__":
    unittest.main()
