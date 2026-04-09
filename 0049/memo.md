# 49. Group Anagrams

## step1

- 問題制約によると小文字のアルファベットのみが出現するが、任意の文字列に対応するように作成する
- 各文字列について、文字数をカウントした辞書をつくる
- カウントの辞書をキーとして、対応する文字列のリストを値とする辞書をつくる
- `TypeError`が発生
  - mutableは辞書のキーにできない
    - https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
  - 言われてみれば、ハッシュを計算しているのにそのオブジェクトがmutableだと問題が起きそう

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_groups = defaultdict(list)
        for s in strs:
            character_to_count = Counter()
            for c in s:
                character_to_count[c] += 1
            anagrams_groups[character_to_count].append(s)

        return list(anagrams_groups.values())
```

- 文字列をソートして、それをキーにすればよい
  - `sorted`で帰って来るのはリスト(mutable)なので、`tuple`でタプル(immutable)にする

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_groups = defjaultdict(list)
        for s in strs:
            sorted_s = tuple(sorted(s))
            anagrams_groups[sorted_s].append(s)

        return list(anagrams_groups.values())
```

## step2

- `frozenset`というものも、辞書のキーに使えるらしい
- `"".join()`を使った解答が多かった。 
  - 文字のタプルをキーにするより、一つの文字列をキーにする方が自然に思えるし、空間計算量的にも有利そう

- `anagrams_groups`は`sorted_to_anagrams`のほうが分かりやすそう。
  - https://github.com/Kazuuuuuuu-u/arai60/pull/15/changes#r2958847911

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_to_anagrams = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            sorted_to_anagrams[sorted_s].append(s)

        return list(sorted_to_anagrams.values())
```

## step3

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_to_anagrams = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            sorted_to_anagrams[sorted_s].append(s)
        return list(sorted_to_anagrams.values())
```
