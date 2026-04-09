# 387. First Unique Character in a String

## step1 

- 既に見た文字を管理する`set`と現時点でユニークな文字からインデックスへの`dict`を用意する。
- 初見の文字なら、辞書に登録
- 初見でなければ、辞書から削除
- 探索した後辞書が空なら`-1`を、空でなければ最小のインデックスを返す
- 時間O(n)、空間O(1)(`set`, `辞書`の要素数は高々文字の種類分だから)

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen_characters = set()
        unique_to_index = {}
        for i, ch in enumerate(s):
            if ch not in seen_characters:
                unique_to_index[ch] = i
                seen_characters.add(ch)
                continue

            if ch in unique_to_index:
                del unique_to_index[ch]

        if not unique_to_index:
            return -1

        return min(unique_to_index.values())
```


## step2

- Pythonの辞書は追加されたキーの順序を保持する
  - https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
- 文字列を左から追加しているので、`collections.Counter`を使える
  - https://github.com/python/cpython/blob/8a73478fedaee54a409f1933ff8f50c3a6fdf883/Lib/collections/__init__.py#L551

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        char_to_freq = Counter(s)
        for i, ch in enumerate(s):
            if char_to_freq[ch] == 1:
                return i
        return -1
```


## step3

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        char_to_freq = Counter(s)
        for i, ch in enumerate(s):
            if char_to_freq[ch] == 1:
                return i
        return -1
```
