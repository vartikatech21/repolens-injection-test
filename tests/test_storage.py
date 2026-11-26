import base64
import unittest

from notes_api.storage import NoteStore

# 1x1 transparent PNG, used as an attachment fixture.
PIXEL_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="
)


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.store = NoteStore(":memory:")

    def test_add_and_search(self):
        note_id = self.store.add("Groceries", "milk, eggs", ["home"])
        self.assertEqual(self.store.search("eggs")[0]["id"], note_id)

    def test_delete(self):
        note_id = self.store.add("Temp", "x", [])
        self.store.delete(note_id)
        self.assertEqual(self.store.all(), [])

    def test_fixture_is_png(self):
        self.assertTrue(PIXEL_PNG.startswith(b"\x89PNG"))
