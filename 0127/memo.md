# 127. Word Ladder

## step1

- 一文字違いの文字同士が結ばれたグラフの最短経路を求める問題と見なせる
- 最短経路を求めるを求めるので、BFSが効率的になりそう
- 文字列の比較にO(L)かかるので、時間計算量はO(LN^2)
- `L <= 10`, `N <= 5000`なので、オーダーで見ると実行時間は25秒位になりそう

- 実行してみると、実行3秒位で通った
- もう少し詳細に実行時間を見積もる
  - BFSのループでwordの比較は重複なしなので、N/(N-1)/2回、最悪の場合で1250万回程度
  - ランダムの二文字の頭から二文字が被る確率は(1/26)^2でほぼ0と見なせるので、`is_neighbor`内のループは大体2回程度で終わる
  - よって、`is_neighbor`は呼び出しと中の演算数回分で100ナノ秒オーダーくらいのコストがかかりそう。
  - 以上より、12.5M * 100ns = 1.25秒 くらいで処理出来そう？
- 楽観的に見積もってもギリギリなので、テストケースがそこまでシビアでなかったのが通った理由のような気がする

```python
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def is_neighbor(s1: str, s2: str):
            if len(s1) != len(s2):
                raise ValueError("String must be of equl length.")
            if s1 == s2:
                return False
            difference_count = 0
            for i in range(len(s1)):
                if s1[i] != s2[i]:
                    difference_count += 1
                    if difference_count > 1:
                        return False
            return True

        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        if beginWord in word_set:
            word_set.remove(beginWord)

        queue = deque([(beginWord, 1)])
        while queue:
            word, step = queue.popleft()
            if word == endWord:
                return step
            for next_word in list(word_set):
                if next_word not in word_set:
                    continue
                if is_neighbor(word, next_word):
                    queue.append((next_word, step + 1))
                    word_set.remove(next_word)
        return 0
```

## step2

- パターンベースの手法を用いると、O(NL)で隣接リストを構成できる
  - 各文字列のi文字目を除去したパターンをキーにして、同じパターンを持つ文字列をグループ化する
    - 例: `hot` → `(*ot, h*t, ho*)`
    - `hot`と`hit`はどちらも`h*t`というパターンを持つため、1文字違いと判定できる
- `pattern_to_words`の構築にO(NL)、BFSの探索で各単語はL個のパターンを生成し、各パターンのリストを走査するが、全体で各単語は高々L回参照されるのでO(NL)

- キューには`frontier`という名前をつけるのがよさそう
- `yield`を使うと簡潔にかけそう

```python
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def generate_patterns(word: str) -> Iterator[tuple[str, str]]:
            for i in range(len(word)):
                yield (word[:i], word[i + 1 :])

        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        if beginWord in word_set:
            word_set.remove(beginWord)

        pattern_to_words = defaultdict(list)
        for word in word_set:
            for pattern in generate_patterns(word):
                pattern_to_words[pattern].append(word)

        frontier = deque([(beginWord, 1)])
        while frontier:
            word, step = frontier.popleft()
            if word == endWord:
                return step

            for pattern in generate_patterns(word):
                for neighbor in pattern_to_words[pattern]:
                    if neighbor in word_set:
                        word_set.remove(neighbor)
                        frontier.append((neighbor, step + 1))

        return 0
```

## step3

```python
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def generate_patterns(word: str) -> Iterator[tuple[str, str]]:
            for i in range(len(word)):
                yield (word[:i], word[i + 1 :])

        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        if beginWord in word_set:
            word_set.remove(beginWord)

        pattern_to_words = defaultdict(list)
        for word in word_set:
            for pattern in generate_patterns(word):
                pattern_to_words[pattern].append(word)

        frontier = deque([(beginWord, 1)])
        while frontier:
            word, step = frontier.popleft()
            if word == endWord:
                return step

            for pattern in generate_patterns(word):
                for neighbor in pattern_to_words[pattern]:
                    if neighbor in word_set:
                        word_set.remove(neighbor)
                        frontier.append((neighbor, step + 1))
        return 0
```
