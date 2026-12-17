# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.2 - Text Forensics & Password Policy Auditor

import re
import string


def mask_email(match: re.Match) -> str:
    email = match.group(0)
    local, domain = email.split("@", 1)
    if len(local) <= 2:
        masked_local = local[0] + "*" * (len(local) - 1)
    else:
        masked_local = local[:2] + "*" * (len(local) - 2)
    return f"{masked_local}@{domain}"


def mask_phone(match: re.Match) -> str:
    phone = match.group(0)
    digits = [c for c in phone if c.isdigit()]
    if len(digits) >= 4:
        return "*" * (len(digits) - 4) + "".join(digits[-4:])
    return phone


def analyze_text(paragraph: str) -> dict:
    words = paragraph.split()
    cleaned_words = [w.strip(string.punctuation) for w in words]
    cleaned_words = [w for w in cleaned_words if w]

    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    uppercase = sum(1 for c in paragraph if c.isupper())
    lowercase = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    special_symbols = len(paragraph) - (uppercase + lowercase + digits + spaces)

    palindrome_words = sorted(
        {w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]}
    )
    reversed_words = [w[::-1] for w in words]

    masked_preview = re.sub(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        mask_email,
        paragraph,
    )
    masked_preview = re.sub(r"\b\d{10}\b", mask_phone, masked_preview)

    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "uppercase": uppercase,
        "lowercase": lowercase,
        "digits": digits,
        "special_symbols": special_symbols,
        "spaces": spaces,
        "palindrome_words": palindrome_words,
        "reversed_preview": " ".join(reversed_words),
        "masked_preview": masked_preview,
    }


def audit_password(password: str) -> tuple[int, dict[str, bool], str]:
    rules = {
        "Length >= 10": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains at least one digit": any(c.isdigit() for c in password),
        "Contains at least one symbol": any(c in string.punctuation for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())
    if score == 5:
        rating = "Strong"
    elif score >= 3:
        rating = "Moderate"
    else:
        rating = "Weak"
    return score, rules, rating


def main() -> None:
    print("=== Text Forensics & Password Policy Auditor ===")
    paragraph = input("Enter a multi-word paragraph: ").strip()
    password = input("Enter a candidate password to audit: ")

    report = analyze_text(paragraph)
    score, rules, rating = audit_password(password)

    print("\n--- Text Forensics Report ---")
    print(f"Word Count      : {report['word_count']}")
    print(f"Sentence Count  : {report['sentence_count']}")
    print("Character Breakdown:")
    print(f"  Uppercase     : {report['uppercase']}")
    print(f"  Lowercase     : {report['lowercase']}")
    print(f"  Digits        : {report['digits']}")
    print(f"  Special Symb. : {report['special_symbols']}")
    print(f"  Spaces        : {report['spaces']}")
    print(f"Palindrome Words: {', '.join(report['palindrome_words']) if report['palindrome_words'] else 'None'}")
    print(f"Reversed Words  : {report['reversed_preview']}")
    print(f"Masked Preview  : {report['masked_preview']}")

    print("\n--- Password Policy Audit ---")
    for rule, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {rule}")
    print(f"Strength Score  : {score}/5 ({rating})")


if __name__ == "__main__":
    main()
