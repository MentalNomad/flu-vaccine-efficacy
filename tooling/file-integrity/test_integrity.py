import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from integrity import checked, verify_tree


def pin(data):
    return len(data), hashlib.sha256(data).hexdigest()


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.file = self.root / "nested" / "sample.bin"
        self.file.parent.mkdir()
        self.data = b"abc\x00\xff"
        self.file.write_bytes(self.data)
        self.inventory = {"nested/sample.bin": pin(self.data)}

    def test_binary_round_trip(self):
        self.assertEqual(checked(self.file, *pin(self.data)), self.data)

    def test_empty_file_and_empty_directory(self):
        (self.root / "unused").mkdir()
        (self.root / "empty").write_bytes(b"")
        self.inventory["empty"] = pin(b"")
        verify_tree(self.inventory, self.root)

    def test_wrong_size_even_with_matching_digest(self):
        size, digest = pin(self.data)
        for wrong in (size - 1, size + 1):
            with self.subTest(size=wrong), self.assertRaises(ValueError):
                checked(self.file, wrong, digest)

    def test_same_length_substitution(self):
        self.file.write_bytes(b"abc\x00\xfe")
        with self.assertRaisesRegex(ValueError, "unexpected bytes"):
            verify_tree(self.inventory, self.root)

    def test_missing_file(self):
        self.inventory["absent"] = pin(b"")
        with self.assertRaisesRegex(ValueError, "unexpected scratch file set"):
            verify_tree(self.inventory, self.root)

    def test_extra_file(self):
        (self.root / "extra").write_bytes(b"extra")
        with self.assertRaisesRegex(ValueError, "unexpected scratch file set"):
            verify_tree(self.inventory, self.root)

    def test_empty_inventory(self):
        empty = self.root / "empty"
        empty.mkdir()
        verify_tree({}, empty)
