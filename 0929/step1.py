from typing import List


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

        return local + "@" + domain
