"""Shortest unique prefix for every word in a list, built from
scratch via a trie: for each word, the shortest prefix that no
other word in the list also starts with - found by building a
trie where every node tracks how many words pass through it, then
walking down each word's path until that count drops to 1."""

from __future__ import annotations

__all__ = ["shortest_unique_prefixes"]


class _TrieNode:
    __slots__ = ("children", "pass_count")

    def __init__(self) -> None:
        self.children: dict[str, "_TrieNode"] = {}
        self.pass_count = 0


def _build_trie(words: set[str]) -> _TrieNode:
    root = _TrieNode()
    for word in words:
        node = root
        node.pass_count += 1
        for ch in word:
            if ch not in node.children:
                node.children[ch] = _TrieNode()
            node = node.children[ch]
            node.pass_count += 1
    return root


def shortest_unique_prefixes(words: list[str]) -> dict[str, str]:
    """Returns, for each distinct word in `words`, the shortest
    prefix of it that no other distinct word in the list also
    starts with.

    `pass_count` at a trie node counts how many *distinct* input
    words pass through that node (share that prefix) - duplicate
    occurrences of the same word are collapsed first, since a word
    being repeated in the list doesn't make its prefix any less
    unique relative to the *other* distinct words. Walking a
    word's own path from the root, the first node whose
    `pass_count` is 1 is the point where this word's prefix stops
    being shared with any other distinct word - everything from
    the root up to and including that character is the shortest
    unique prefix.

    A word that is itself a prefix of another distinct word in the
    list never reaches a `pass_count` of 1 strictly before its own
    last character, since every node along its path is also shared
    by the longer word; in that case the whole word is returned as
    its own "shortest unique prefix," since no shorter one exists
    that excludes the other word.
    """
    distinct_words = set(words)
    root = _build_trie(distinct_words)
    result: dict[str, str] = {}

    for word in distinct_words:
        node = root
        prefix_chars: list[str] = []
        for ch in word:
            node = node.children[ch]
            prefix_chars.append(ch)
            if node.pass_count == 1:
                break
        result[word] = "".join(prefix_chars)

    return result
