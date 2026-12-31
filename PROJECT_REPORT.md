# Project Report: Date Format Converter

| Field | Details |
| :--- | :--- |
| **Project Title** | Date Format Converter |
| **Author** | Aditya Gupta |
| **Language** | Python 3 |
| **Dependencies** | Standard Library (`re`) |
| **Input File** | `B'day.txt` |
| **Repository** | `adityagupta8136-create/date-format-converter` |

---

## 1. Abstract

The **Date Format Converter** is a Python utility designed to automate the standardization of dates inside plain-text files. Using regular expressions from Python's built-in `re` module, it reads text from `B'day.txt`, locates dates written in `DD-MM-YYYY` format, and converts them to ISO 8601-style `YYYY-MM-DD` format without altering surrounding content.

---

## 2. Problem Statement

Dates in informal text files (such as birthday lists, notes, and logs) are frequently stored in `DD-MM-YYYY` format. Manually reformatting these entries is slow, repetitive, and error-prone. Standardizing dates to `YYYY-MM-DD` improves consistency, readability, and chronological sorting across systems.

---

## 3. Objectives

1. Read plain-text data cleanly from an external file (`B'day.txt`).
2. Identify `DD-MM-YYYY` date patterns accurately using regular expressions.
3. Reformat matched dates into `YYYY-MM-DD` while preserving all non-date text.
4. Implement the solution in a clean, modular, zero-dependency Python script.

---

## 4. Tools and Technologies

- **Programming Language:** Python 3.x
- **Standard Library Module:** `re` (Regular Expressions)
- **File I/O:** Built-in `open()` with a `with` context manager
- **Version Control:** Git / GitHub

---

## 5. Methodology and Design

The script is organized into three focused functions inside `date_converter.py`:

### 5.1 `read_file(filepath)`
Opens the specified file in read mode (`'r'`) using a `with` context manager to ensure the file handle is closed properly even if an error occurs, then returns the full text content as a string.

### 5.2 `convert_dates(text)`
Performs pattern matching and replacement via `re.sub()`:

```python
date_pattern = r'\b(\d{2})-(\d{2})-(\d{4})\b'
converted = re.sub(date_pattern, r'\3-\2-\1', text)
```

| Regex Component | Meaning |
| :--- | :--- |
| `\b` | Word boundary to avoid matching substrings of longer numbers |
| `(\d{2})` (Group 1) | Captures the two-digit day (`DD`) |
| `-` | Literal hyphen separator |
| `(\d{2})` (Group 2) | Captures the two-digit month (`MM`) |
| `-` | Literal hyphen separator |
| `(\d{4})` (Group 3) | Captures the four-digit year (`YYYY`) |
| `\3-\2-\1` | Replacement template producing `YYYY-MM-DD` |

### 5.3 `main()`
Coordinates execution by calling `read_file("B'day.txt")`, passing the resulting text to `convert_dates(text)`, and printing the formatted output to the console with a header (`🗓 Converted Text:`). The `if __name__ == "__main__":` guard ensures `main()` runs only when the file is executed directly.

---

## 6. Testing and Verified Output

The script was executed using the included sample `B'day.txt` file via `python3 date_converter.py`.

### Sample Input (`B'day.txt`)

```text
Aarav's birthday: 15-08-2002
Priya's birthday: 04-11-2003
Rohan's birthday: 27-01-2001
Meera's birthday: 30-06-2004
```

### Observed Output

```text
🗓 Converted Text:
Aarav's birthday: 2002-08-15
Priya's birthday: 2003-11-04
Rohan's birthday: 2001-01-27
Meera's birthday: 2004-06-30
```

All four dates were accurately converted from `DD-MM-YYYY` to `YYYY-MM-DD`, while names and surrounding text remained intact.

---

## 7. Complexity Analysis

- **Time Complexity:** `O(n)`, where `n` is the length of the input text, because reading the file and performing the single-pass regex substitution scale linearly with input size.
- **Space Complexity:** `O(n)` to hold the original and converted text strings in memory.

---

## 8. Limitations and Edge Cases

- **No Calendar Validation:** The regex matches digit counts only, so invalid dates such as `32-13-2025` or `00-00-1999` are still transformed.
- **Single Input Format:** Only hyphen-separated `DD-MM-YYYY` dates are matched; formats like `D-M-YYYY`, `DD/MM/YYYY`, or `MM-DD-YYYY` are not converted (or could be misordered if `MM-DD-YYYY` is supplied).
- **Hardcoded File Path:** The script expects `B'day.txt` in the current working directory and prints results to stdout instead of writing to an output file.
- **Encoding:** `open(filepath, 'r')` relies on the operating system's default encoding.

---

## 9. Future Enhancements

- Accept input and output file paths via command-line arguments (`argparse`).
- Validate matched dates using Python's `datetime.strptime()` to reject impossible calendar dates.
- Support multiple separators (`/`, `.`, `-`) and single-digit day/month values.
- Specify `encoding='utf-8'` explicitly for cross-platform compatibility.
- Optionally save the converted text to a new output file with an option to preserve the original.

---

## 10. Conclusion

The Date Format Converter demonstrates how a concise Python script using regular expressions can reliably automate text processing and date standardization. With modular functions, zero external dependencies, and linear-time performance, the project serves as a clean and practical example of file handling and regex-based data transformation in Python.

---

*Prepared by **Aditya Gupta***
