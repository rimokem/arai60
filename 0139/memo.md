# 139. Word Break

## step1

部分文字列`s[:i]`が分割可能かを保持する配列`reachable`を用意する。(`reachable[0]`は空文字扱いで到達可能)
`reachable[i]`が True になるのは、

- `reachable[j]`(j < i)が True
- `s[j:i]`が辞書に入っている

の2つが満たされるときである。

2重ループの中で`s[j:i]`を走らせているので、時間計算量はO(n^3)(n=`len(s)`)
n < 300なので実行時間は最悪で、2.7秒程度

```python
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        text_length = len(s)

        reachable = [False] * (text_length + 1)
        reachable[0] = True

        for i in range(1, text_length + 1):
            for j in range(i):
                if reachable[j] and s[j:i] in word_set:
                    reachable[i] = True
                    break

        return reachable[text_length]
```

## step2

step1の解答で、`j`の範囲を`i-j`が`wordDict`の語の長さの最大値(lとする)以内に収まるようにすれば、計算量を O(n l^2)に抑えられる。

参考

- https://github.com/Manato110/LeetCode-arai60/pull/40/changes
- https://github.com/h-masder/Arai60/pull/42/changes

`s`のsuffixで`wordDict`に含まれるものがあれば、`s`からそれを除いたものをスタックに積んで再度探索する、という流れを繰り返す。
時間計算量は、O(nml) 
(`n = lens(s)`, `m = len(wordDict)`, `l=(wordDcitで最大の語の長さ)`)

step1の解答よりも操作として自然だと感じた。

```python
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        reachable = [0]
        visited = set()
        while reachable:
            start = reachable.pop()
            if start == len(s):
                return True
            if start in visited:
                continue
            visited.add(start)
            for word in wordDict:
                if s.startswith(word, start):
                    reachable.append(start + len(word))
        return False
```

## step3

```python
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        reachable = [0]
        visited = set()
        while reachable:
            start = reachable.pop()
            if start == len(s):
                return True
            if start in visited:
                continue
            visited.add(start)
            for word in wordDict:
                if s.startswith(word, start):
                    reachable.append(start + len(word))
        return False
```
