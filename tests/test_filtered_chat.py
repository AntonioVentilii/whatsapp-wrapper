from __future__ import annotations

import unittest
from unittest import mock

from tests.support import database

CHAT = {
    'a': {'timestamp': '10', 'type': 'text'},
    'b': {'timestamp': 20.0, 'type': 'audio'},
    'c': {'timestamp': 'yesterday', 'type': 'text'},
    'd': {'type': 'text'},
    'e': {'timestamp': None, 'type': 'reaction'},
}


def filtered(filters) -> list[str]:
    db = database()
    with mock.patch.object(db, 'get_chat', return_value=CHAT):
        return list(db.get_filtered_chat('39123', filters))


class FilteredChatTest(unittest.TestCase):
    def test_each_operator_compares_numbers_as_floats(self):
        cases = {
            '==': ['b'],
            '!=': ['a'],
            '>': [],
            '<': ['a'],
            '>=': ['b'],
            '<=': ['a', 'b'],
        }
        for operator, kept in cases.items():
            with self.subTest(operator=operator):
                self.assertEqual(filtered([('timestamp', operator, 20.0)]), kept)

    def test_a_string_compares_with_a_float_stored_value_as_a_float(self):
        self.assertEqual(filtered([('timestamp', '==', '20')]), ['b'])

    def test_a_value_that_is_not_a_number_or_a_missing_field_is_skipped(self):
        self.assertEqual(filtered([('timestamp', '<', 100.0)]), ['a', 'b'])

    def test_strings_compare_as_strings(self):
        self.assertEqual(filtered([('type', '==', 'text')]), ['a', 'c', 'd'])

    def test_a_message_matching_any_filter_is_kept(self):
        self.assertEqual(filtered([('type', '==', 'audio'), ('timestamp', '==', 10.0)]), ['a', 'b'])

    def test_a_value_that_cannot_be_a_number_at_all_is_skipped(self):
        self.assertEqual(filtered([('timestamp', '>=', 0.0)]), ['a', 'b'])

    def test_an_unknown_operator_keeps_nothing(self):
        self.assertEqual(filtered([('type', '~', 'text')]), [])


if __name__ == '__main__':
    unittest.main()
