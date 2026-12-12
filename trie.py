"""Prefix tree (trie) with autocompletion and deletion."""
from __future__ import annotations

from typing import Dict, List

_END = "\0"


class Trie:
    """A trie of strings."""

    def __init__(self) -> None:
        self._root: Dict[str, dict] = {}
        self._count = 0

    def insert(self, word: str) -> None:
        if not isinstance(word, str):
            raise TypeError("word must be a str")
        node = self._root
        for character in word:
            node = node.setdefault(character, {})
        if _END not in node:
            node[_END] = {}
            self._count += 1

    def delete(self, word: str) -> bool:
        node = self._root
        for character in word:
            if character not in node:
                return False
            node = node[character]
        if _END not in node:
            return False
        del node[_END]
        self._prune(word)
        self._count -= 1
        return True

    def _prune(self, word: str) -> None:
        chain: List[Dict[str, dict]] = [self._root]
        node = self._root
        for character in word:
            node = node[character]
            chain.append(node)
        for depth in range(len(chain) - 1, 0, -1):
            current = chain[depth]
            parent = chain[depth - 1]
            if current:
                break
            del parent[word[depth - 1]]

    def __contains__(self, word: str) -> bool:
        node = self._root
        for character in word:
            if character not in node:
                return False
            node = node[character]
        return _END in node

    def starts_with(self, prefix: str) -> bool:
        node = self._root
        for character in prefix:
            if character not in node:
                return False
            node = node[character]
        return True

    def count_prefix(self, prefix: str) -> int:
        node = self._root
        for character in prefix:
            if character not in node:
                return 0
            node = node[character]
        return self._count_from(node)

    def _count_from(self, node: Dict[str, dict]) -> int:
        total = 1 if _END in node else 0
        for key, child in node.items():
            if key != _END:
                total += self._count_from(child)
        return total

    def words(self, prefix: str = "") -> List[str]:
        node = self._root
        for character in prefix:
            if character not in node:
                return []
            node = node[character]
        results: List[str] = []
        self._collect(node, prefix, results)
        return sorted(results)

    def _collect(self, node: Dict[str, dict], prefix: str, results: List[str]) -> None:
        if _END in node:
            results.append(prefix)
        for key in sorted(node):
            if key != _END:
                self._collect(node[key], prefix + key, results)

    def __len__(self) -> int:
        return self._count

    def __repr__(self) -> str:
        return f"Trie(words={self._count})"
