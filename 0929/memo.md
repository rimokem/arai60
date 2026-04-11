# 929. Unique Email Addresses

## step1

- メールアドレスを正規化して、`set`で他に一致するアドレスがあるか確認すればよい 
- アドレスを正規化する処理は他でも使いそうなので、関数に切り分ける
- `str`のメソッドを使ったが、内部でどのような処理をしているか分からず、計算量が見積もれなかった
  - 高々O(n)だとは思う
  - step2で確認する
- メールアドレスの仕様が気になったので、これもstep2で確認する。

```python
class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen_emails = set()
        unique_count = 0
        for email in emails:
            normalized_email = self._normalize_email(email)
            if normalized_email not in seen_emails:
                seen_emails.add(normalized_email)
                unique_count += 1
        return unique_count

    def _normalize_email(self, email: str) -> str:
        parts = email.split("@")
        local = parts[0]
        domain = parts[1]

        local = local.split("+")[0]
        local = "".join(local.split("."))

        return f"{local}@{domain}"
```


## step2

- cpythonで`str`のメソッドの実装を確認した
  - どれもおそらくO(n)になっていそう
  - https://github.com/python/cpython/tree/main/Objects/stringlib

- 比較のために正規化する場合は`normalize`より`canonicalize`のほうが適切らしい
  - https://github.com/t0hsumi/leetcode/pull/14/changes#r1929544842

- `.`を削除するには、`replace`を使った方が読みやすく、効率的

- `set`の長さを確認すれば良いので、別途変数を用いてカウントする必要はない

### メールアドレスの仕様

メールアドレスの仕様([RFC 5322](https://www.rfc-editor.org/rfc/rfc5322))の関係がありそうな箇所をLLMを用いつつ読んだ。

#### メールアドレスの定義

メールアドレスは、
```
addr-spec = local-part "@" domain
```
と定義されていて、`local-part`は、
```
local-part = dot-atom / quoted-string / obs-local-part
```
と定義されている。

`dot-atom`は数字、アルファベット、一部の記号(`!#$%&'*+-/=?^_{|}~`)からなる文字列を`.`で連結したものをあらわす。

`quoted-string`は`"`で囲まれた(ほぼ)任意の文字列をあらわす。

`obs-local-part`は以前の`local-part`の仕様で、上記に加えて`.`で区切られるセグメントが`quoted-string`でもよい。
つまり、`abc."efg"@mail.com`のようなアドレスが許容される。
これは後方互換性のために残されており、新規作成は禁止されている。

これらを踏まえると、`"`に囲まれた部分に`@`が入る可能性がある。
幸いドメイン名には`@`が含まれないルールなので、一番最後の`@`の後がドメイン名である。

また、今回の問題制約上反映できないが、

- `+`を用いたエイリアス
- `.`の無視

はGmailなどの一部プロバイダの独自仕様のようなので、実際は同一視してはいけない場合もある。

以上より、新しく以下の条件でコードを書き直す。

- `emails`には任意のメールアドレスが含まれている
  - 有効なアドレスであることは保証されているとする
- `"`に囲まれていない`+`以降は無視する
- `"`に囲まれていない`.`は無視する

```python
class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen_emails = set()
        for email in emails:
            seen_emails.add(self._canonicalize_email(email))
        return len(seen_emails)

    def _canonicalize_email(self, email: str) -> str:
        local, domain = email.rsplit("@", 1)
        return f"{self._canonicalize_local(local)}@{domain}"

    def _canonicalize_local(self, local: str) -> str:
        valid_characters = []
        in_quote = False
        for ch in local:
            if in_quote:
                if ch == '"':
                    in_quote = False
                valid_characters.append(ch)
            else:
                if ch == '"':
                    in_quote = True
                    valid_characters.append(ch)
                elif ch == "+":
                    break
                elif ch == ".":
                    pass
                else:
                    valid_characters.append(ch)
        return "".join(valid_characters)
```


## step3

```python
class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen_emails = set()
        for email in emails:
            seen_emails.add(self._canonicalize_email(email))
        return len(seen_emails)

    def _canonicalize_email(self, email: str) -> str:
        local, domain = email.rsplit("@", 1)
        return f"{self._canonicalize_local(local)}@{domain}"

    def _canonicalize_local(self, local: str) -> str:
        valid_characters = []
        in_quote = False
        for ch in local:
            if in_quote:
                if ch == '"':
                    in_quote = False
                valid_characters.append(ch)
            else:
                if ch == '"':
                    in_quote = True
                    valid_characters.append(ch)
                elif ch == "+":
                    break
                elif ch == ".":
                    pass
                else:
                    valid_characters.append(ch)
        return "".join(valid_characters)
```
