import tempfile
import unittest
from pathlib import Path

from todo.store import TodoStore


class TodoStoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = TodoStore(Path(self.tmp.name) / "todo.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_empty_when_file_missing(self):
        self.assertEqual(self.store.load(), [])

    def test_add_assigns_increasing_ids(self):
        first = self.store.add("Eins")
        second = self.store.add("Zwei")
        self.assertEqual((first["id"], second["id"]), (1, 2))
        self.assertEqual(len(self.store.load()), 2)

    def test_complete_marks_task_done(self):
        self.store.add("Eins")
        self.store.complete(1)
        self.assertTrue(self.store.load()[0]["done"])

    def test_remove_deletes_task(self):
        self.store.add("Eins")
        self.store.remove(1)
        self.assertEqual(self.store.load(), [])

    def test_unknown_id_raises(self):
        with self.assertRaises(KeyError):
            self.store.complete(42)

    def test_umlauts_are_preserved(self):
        self.store.add("Prüfung für Müller")
        self.assertEqual(self.store.load()[0]["title"], "Prüfung für Müller")


if __name__ == "__main__":
    unittest.main()
