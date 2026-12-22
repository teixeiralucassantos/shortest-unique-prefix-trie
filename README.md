# shortest-unique-prefix-trie

Shortest unique prefix for every word in a list, built entirely
from scratch via a trie: the shortest prefix of each word that no
other distinct word in the list also starts with.

## Decisions worth knowing

- **Uniqueness is judged against distinct words, not raw
  occurrence counts** - this was a real bug found during smoke
  testing. The first version built the trie from the raw input
  list, so a word repeated twice would never reach a `pass_count`
  of 1 (both copies kept the count at 2 or higher), incorrectly
  forcing its own repetition to count as a "conflict." The fix was
  deduplicating the word list (`set(words)`) before building the
  trie: a word's own repetition must not block its prefix from
  being considered unique relative to the *other* distinct words.
- **Each trie node tracks `pass_count`**: how many distinct input
  words pass through that node. Walking a word's own path from the
  root, the first node where `pass_count` drops to 1 is exactly
  where this word's prefix stops being shared with any other
  word - everything up to and including that character is the
  answer.
- **A word that is itself a prefix of a longer word in the list
  needs its own full length** - every prefix of `"car"` is also a
  prefix of `"carpet"`, so `pass_count` never reaches 1 before the
  very last character of `"car"`, and the whole word is correctly
  returned as its own shortest unique prefix.

## Usage

```python
from shortest_unique_prefix_trie import shortest_unique_prefixes

shortest_unique_prefixes(["zebra", "dog", "duck", "dove"])
# {"zebra": "z", "dog": "dog", "duck": "du", "dove": "dov"}
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a CLI-autocomplete
scenario, the word-is-a-prefix-of-another-word case, the
duplicate-words regression case, a single word, and 300 random
word lists matched against a direct brute-force prefix search.

- `test_a_word_repeated_twice_is_still_uniquely_identified` is the
  regression test for the real bug described above.
- `test_many_random_word_lists_match_a_brute_force_prefix_search`
  is the strongest available correctness check - confirming the
  trie-based approach agrees with brute force across many
  combinations of shared prefixes and duplicates.

## Known limitations

- This finds the shortest prefix unique *within the given list*;
  adding a new word later could make a previously unique prefix
  ambiguous again, and this implementation does not support
  incremental updates - the whole list is reprocessed each call.
- Only works over sequences of hashable, comparable elements (such
  as strings); it does not generalize to, for example, prefixes of
  arbitrary binary data without modification.
