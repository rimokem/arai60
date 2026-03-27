# 20. Valid Parentheses

## step1

- スタックを使えば良さそう。
  - 開き括弧が来たらpushする。
  - 閉じ括弧が来たらpopして対応する括弧か調べる。
  - 最後にスタックが空になってればOK。
- `deque`を使おうかと考えたが、とりあえず組み込み関数の範囲で実装する。

```python
class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = {'(', '{', '['}
        stack = []

        for char in s:
            if char in open_brackets:
                stack.append(char)
                continue

            if not stack:
                return False
            open = stack.pop()

            if open == '(' and char == ')':
                continue
            if open == '{' and char == '}':
                continue
            if open == '[' and char == ']':
                continue

            return False

        if stack:
            return False
        else:
            return True
```

## step2

- 括弧の対応を取るには辞書を使うのが良い。
  - コードが短くなり、拡張性も高い。
- 辞書の名前はキーと値の対応が分かるようにすると情報量が増えて良い。
  - https://github.com/aki235/Arai60/pull/6#discussion_r2656151688
- `open`を変数として使ったが、組み込み関数の`open`と被っていて危険。

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_to_close = {"(": ")", "{": "}", "[": "]"}
        for char in s:
            if char in open_to_close:
                stack.append(char)
                continue

            if not stack:
                return False
            open_bracket = stack.pop()

            if char != open_to_close[open_bracket]:
                return False

        return not stack
```

## step3

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_to_close = {"(": ")", "{": "}", "[": "]"}
        for char in s:
            if char in open_to_close:
                stack.append(char)
                continue

            if not stack:
                return False
            open_bracket = stack.pop()

            if char != open_to_close[open_bracket]:
                return False

        return not stack
```