# py-trie

A trie supporting insertion, exact lookup, prefix counting, sorted autocompletion and deletion with path pruning.

A data structure written in Python — no third-party dependencies, no build magic, just the code and the tests that prove it behaves.

## Highlights

- O(len(word)) lookup independent of the number of words
- Sorted autocompletion for a prefix
- Deletion that prunes empty branches

Domain: data-structure. Keywords: `trie`, `prefix-tree`, `autocomplete`.

## Layout

```text
.
├── trie.py           # implementation
├── demo.py               # runnable example
├── tests/
│   ├── __init__.py
│   └── test_trie.py
├── Makefile
├── CHANGELOG.md
└── .github/workflows/ci.yml
```

## Quick start

```python
from trie import Trie

trie = Trie()
for word in ("parser", "parsing", "party"):
    trie.insert(word)

print(trie.words("par"))        # ['parser', 'parsing', 'party']
print(trie.count_prefix("par")) # 3
```

## API

| Symbol | Description |
| --- | --- |
| `insert(word)` | Add a word (idempotent). |
| `word in trie` | Exact membership test. |
| `words(prefix='')` | Sorted autocompletion list. |
| `delete(word) -> bool` | Remove a word and prune empty branches. |

## Tests

```bash
make test
```

The suite is plain `unittest` for Python and a self-contained assert harness for C. Both run with zero external services, which keeps the build reproducible on a Raspberry Pi.

## Design notes

Words are stored as-is and are case sensitive. The tree is not thread-safe and does not compress single-child chains (no radix tree).

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Samy Alderson.
