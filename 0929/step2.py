from typing import List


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
