from __future__ import annotations

import unittest

from trie import Trie

class TestTrie(unittest.TestCase):
    def test_insert_and_lookup(self) -> None:
        trie = Trie()
        for word in ("car", "cart", "carbon", "dog"):
            trie.insert(word)
        self.assertIn("car", trie)
        self.assertIn("carbon", trie)
        self.assertNotIn("ca", trie)
        self.assertEqual(len(trie), 4)

    def test_autocompletion_and_counting(self) -> None:
        trie = Trie()
        for word in ("car", "cart", "carbon", "cartoon", "dog"):
            trie.insert(word)
        self.assertEqual(trie.words("car"), ["car", "carbon", "cart", "cartoon"])
        self.assertEqual(trie.count_prefix("car"), 4)
        self.assertEqual(trie.words("z"), [])
        self.assertTrue(trie.starts_with("car"))

    def test_delete_prunes_branches(self) -> None:
        trie = Trie()
        trie.insert("cart")
        self.assertTrue(trie.delete("cart"))
        self.assertFalse(trie.delete("cart"))
        self.assertFalse(trie.starts_with("c"))
        trie.insert("car")
        trie.insert("cart")
        self.assertTrue(trie.delete("car"))
        self.assertIn("cart", trie)
        self.assertNotIn("car", trie)

if __name__ == '__main__':
    unittest.main()
