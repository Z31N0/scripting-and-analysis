
# 📘 Regular Expressions (Regex) Tutorial

Regex (Regular Expressions) are powerful patterns used for string searching and manipulation. In Python, they are handled with the `re` module.

---

## 🧠 Basic Syntax

| Symbol | Meaning                             | Example        | Matches                    |
|--------|-------------------------------------|----------------|----------------------------|
| `.`    | Any character except newline         | `a.c`          | `abc`, `a9c`, `a_c`        |
| `^`    | Start of string                      | `^a`           | `apple` (`a` at start)     |
| `$`    | End of string                        | `e$`           | `apple` (`e` at end)       |
| `*`    | 0 or more of previous                | `ab*`          | `a`, `ab`, `abbb`          |
| `+`    | 1 or more of previous                | `ab+`          | `ab`, `abbb` (not `a`)     |
| `?`    | 0 or 1 of previous                   | `ab?`          | `a`, `ab`                  |
| `{n}`  | Exactly n times                      | `a{3}`         | `aaa`                      |
| `{n,}` | n or more times                      | `a{2,}`        | `aa`, `aaa`, `aaaa`        |
| `{n,m}`| Between n and m times                | `a{2,4}`       | `aa`, `aaa`, `aaaa`        |
| `[]`   | Set of characters                    | `[aeiou]`      | any vowel                  |
| `|`    | OR operator                          | `cat|dog`      | `cat` or `dog`             |
| `()`   | Grouping                             | `(ab)+`        | `ab`, `abab`, `ababab`     |
| `\`   | Escape special char / metacharacter  | `\.`          | literal dot `.`            |

---

## 🧪 Common Patterns

| Pattern        | Matches                           |
|----------------|-----------------------------------|
| `[0-9]`        | Any digit                         |
| `[a-zA-Z]`     | Any letter (upper/lowercase)      |
| `\d`           | Any digit (same as `[0-9]`)       |
| `\D`           | Any non-digit                     |
| `\w`           | Any word char (letters, digits, _)|
| `\W`           | Non-word character                |
| `\s`           | Whitespace (space, tab, newline)  |
| `\S`           | Non-whitespace                    |

---

## 🔧 Python Examples

```python
import re

# Match a string that starts with "a" and followed by zero or more "b"
pattern = r"ab*"
match = re.fullmatch(pattern, "abbb")
print("Match!" if match else "No match")
```

### More Useful Functions:

```python
re.match(pattern, string)      # Match at start of string
re.fullmatch(pattern, string)  # Full string must match
re.search(pattern, string)     # Search for first match
re.findall(pattern, string)    # Return all matches in a list
re.sub(pattern, repl, string)  # Replace matches with repl
```

---

## 🧼 Tip: Raw Strings (`r"..."`)

Always use raw strings for regex in Python to avoid escaping issues:

```python
r"\d+"  # Correct
"\\d+"  # Also valid, but harder to read
```

---

## 🔍 Try it Yourself

Free online regex testers:
- [regex101.com](https://regex101.com/)
- [pythex.org](https://pythex.org/)


---

## 🧩 Advanced Syntax

| Symbol         | Meaning                                      | Example              | Matches                           |
|----------------|----------------------------------------------|----------------------|-----------------------------------|
| `(?=...)`      | Positive lookahead (followed by)             | `a(?=b)`             | `a` if followed by `b`            |
| `(?!...)`      | Negative lookahead (not followed by)         | `a(?!b)`             | `a` not followed by `b`           |
| `(?<=...)`     | Positive lookbehind (preceded by)            | `(?<=a)b`            | `b` preceded by `a`               |
| `(?<!...)`     | Negative lookbehind (not preceded by)        | `(?<!a)b`            | `b` not preceded by `a`           |
| `(?#...)`      | Comment                                      | `a(?#this is a comment)b` | `ab`                          |
| `(?P<name>...)`| Named capturing group                        | `(?P<word>\w+)`     | Captures a word as "word"         |
| `(?P=name)`    | Backreference to named group                 | `(?P<word>\w+) \1` | `word word`                       |
| `\A`           | Start of string (same as `^`, stricter)      | `\Aabc`              | Matches `abc` at very start       |
| `\Z`           | End of string (same as `$`, stricter)        | `abc\Z`              | Matches `abc` at very end         |
| `\b`           | Word boundary                                | `\bis\b`            | Matches `is` as a whole word      |
| `\B`           | Non-word boundary                            | `\Bis\B`            | Matches `is` not at boundary      |

---

## 🧠 Grouping & Backreferences

### Capture Groups:
```python
pattern = r"(\w+)@(\w+\.com)"
match = re.search(pattern, "Email: test@example.com")
print(match.group(1))  # test
print(match.group(2))  # example.com
```

### Named Groups:
```python
pattern = r"(?P<user>\w+)@(?P<domain>\w+\.com)"
match = re.search(pattern, "test@example.com")
print(match.group('user'))   # test
print(match.group('domain')) # example.com
```

---

## 🔁 Regex Flags

| Flag           | Description                               | Usage         |
|----------------|-------------------------------------------|---------------|
| `re.IGNORECASE` or `re.I` | Case-insensitive matching        | `re.search(p, s, re.I)` |
| `re.MULTILINE` or `re.M`  | `^` and `$` match line ends      | `re.search(p, s, re.M)` |
| `re.DOTALL` or `re.S`     | `.` matches newline              | `re.search(p, s, re.S)` |
| `re.VERBOSE` or `re.X`    | Allow multiline, commented regex | Useful for complex patterns |

---

Let me know if you want real-world examples (like validating emails, passwords, etc.) or interactive practice tasks!
