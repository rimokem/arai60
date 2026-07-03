# 3. Longest Substring Without Repeating Characters

## step1

substring の左端を指すポインタ`left`と右端を指すポインタ`right`を用意し、これらを動かしていく。
この際、各文字が出現する一番右の位置を辞書に記録する。
以下の手順でポインタを更新していく。

1. `right`を一つ右に動かす
2. `left`から`right - 1`の間に`s[right]`が存在するかチェックする
3. 存在すれば、その位置 + 1 の箇所に`left`を移動させる
4. 現在の substring の長さが最大なら更新
5. 辞書の`s[right]`の値を更新
6. 1 に戻る

ポインタを左から右に動かすだけなので、O(n)。
`n <= 5 * 10^4` であることと、ループ内の処理が一回あたり100ns程度かかるとすると、実行時間は5ms程度。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_to_index = {}
        max_length = 0
        left = 0
        for right, ch in enumerate(s):
            if ch in char_to_index and char_to_index[ch] >= left:
                left = char_to_index[ch] + 1
            max_length = max(max_length, right - left + 1)
            char_to_index[ch] = right
        return max_length
```

## step2

### step2-1

https://github.com/kazuki-official/leetcode/pull/49/changes

`set`を使ってウィンドウ内の文字の有無を扱う解法。
重複があったときは、無くなるまで`left`を動かす。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        left = 0
        chars_in_window = set()

        for right in range(len(s)):
            while s[right] in chars_in_window:
                chars_in_window.remove(s[left])
                left += 1

            max_length = max(max_length, right - left + 1)
            chars_in_window.add(s[right])

        return max_length
```

### step2-2

https://github.com/naoto-iwase/leetcode/pull/49

`find`を使った解法。(https://docs.python.org/3/library/stdtypes.html#str.find)
時間計算量はO(n^2)だが、空間計算量が O(1)で済む。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        left = 0

        for right in range(len(s)):
            found = s.find(s[right], left, right + 1)
            if found != right:
                left = found + 1
            max_length = max(max_length, right - left + 1)

        return max_length
```
