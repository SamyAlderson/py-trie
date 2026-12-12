from __future__ import annotations

from trie import Trie

def main() -> None:
    trie = Trie()
    for word in ("parse", "parser", "parsing", "party", "path"):
        trie.insert(word)
    print(f"words={len(trie)} prefix(par)={trie.count_prefix('par')}")
    print("suggestions:", ", ".join(trie.words("par")))
    trie.delete("party")
    print("after delete:", ", ".join(trie.words("par")))


if __name__ == "__main__":
    main()
