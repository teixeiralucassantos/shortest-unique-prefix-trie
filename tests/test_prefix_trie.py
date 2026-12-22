import random

from shortest_unique_prefix_trie import shortest_unique_prefixes


def _brute_force_prefix(word, distinct_others):
    for length in range(1, len(word) + 1):
        prefix = word[:length]
        if not any(other.startswith(prefix) for other in distinct_others):
            return prefix
    return word


def _brute_force_all(words):
    distinct = list(set(words))
    return {
        word: _brute_force_prefix(word, [o for o in distinct if o != word])
        for word in distinct
    }


class TestKnownExamples:
    def test_a_classic_mixed_wordlist(self):
        result = shortest_unique_prefixes(["zebra", "dog", "duck", "dove"])
        assert result == {"zebra": "z", "dog": "dog", "duck": "du", "dove": "dov"}

    def test_a_single_word(self):
        assert shortest_unique_prefixes(["hello"]) == {"hello": "h"}


class TestOneWordIsAPrefixOfAnother:
    def test_the_shorter_word_needs_its_full_length(self):
        """'car' can never be uniquely identified by any prefix
        shorter than itself, since every prefix of 'car' is also a
        prefix of 'carpet' - the whole word is the only option."""
        result = shortest_unique_prefixes(["car", "carpet"])
        assert result["car"] == "car"
        assert result["carpet"] == "carp"


class TestDuplicateWords:
    def test_a_word_repeated_twice_is_still_uniquely_identified(self):
        """A word's own repetition in the list must not block its
        prefix from being considered unique - uniqueness is judged
        against the other *distinct* words, not against raw
        occurrence counts."""
        result = shortest_unique_prefixes(["ab", "ab", "b"])
        assert result == {"ab": "a", "b": "b"}

    def test_the_only_word_repeated_many_times(self):
        assert shortest_unique_prefixes(["a", "a", "a"]) == {"a": "a"}


class TestRandomStressAgainstBruteForce:
    def test_many_random_word_lists_match_a_brute_force_prefix_search(self):
        """The core correctness property: the trie-based shortest
        unique prefix for every distinct word must match a direct
        brute-force search over increasing prefix lengths -
        confirming the pass_count-based trie walk correctly handles
        prefix relationships and duplicate words together."""
        rng = random.Random(1)
        for _ in range(300):
            words = [
                "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
                for _ in range(rng.randint(1, 6))
            ]
            assert shortest_unique_prefixes(words) == _brute_force_all(words)
