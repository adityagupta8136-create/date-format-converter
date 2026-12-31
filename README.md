# Date Format Converter

A lightweight Python script that reads text from a file and converts dates from `DD-MM-YYYY` format to ISO `YYYY-MM-DD` format using regular expressions (`re`).

**Author:** Aditya Gupta

---

## Features

- Reads text content from an input file (`B'day.txt`).
- Detects dates matching the `DD-MM-YYYY` pattern using regex word boundaries.
- Converts matched dates to `YYYY-MM-DD` format while leaving all surrounding text unchanged.
- Uses only the Python standard library (`re`) — no external dependencies required.

---

## Project Structure

```text
date-format-converter/
├── date_converter.py   # Main Python script
├── B'day.txt           # Sample input text file with dates
├── README.md           # Project overview and usage instructions
├── PROJECT_REPORT.pdf  # Formatted PDF project report
├── PROJECT_REPORT.md   # Markdown version of the project report
└── .gitignore          # Standard Python ignore rules
```

---

## How It Works

The script uses Python's built-in `re.sub()` with the pattern:

```python
r'\b(\d{2})-(\d{2})-(\d{4})\b'
```

- `\b` ensures matching only complete date tokens (word boundaries).
- `(\d{2})` captures the day (`\1`).
- `(\d{2})` captures the month (`\2`).
- `(\d{4})` captures the four-digit year (`\3`).

Each match is replaced with `r'\3-\2-\1'`, reordering `DD-MM-YYYY` to `YYYY-MM-DD`.

---

## Requirements

- Python 3.x (no third-party packages needed)

---

## Usage

1. Place your input text inside `B'day.txt` in the same directory as `date_converter.py` (a sample file is included).
2. Run the script:

```bash
python3 date_converter.py
```

### Sample Input (`B'day.txt`)

```text
Aarav's birthday: 15-08-2002
Priya's birthday: 04-11-2003
Rohan's birthday: 27-01-2001
Meera's birthday: 30-06-2004
```

### Sample Output

```text
🗓 Converted Text:
Aarav's birthday: 2002-08-15
Priya's birthday: 2003-11-04
Rohan's birthday: 2001-01-27
Meera's birthday: 2004-06-30
```

---

## Notes & Limitations

- Input dates are assumed to follow `DD-MM-YYYY` (two-digit day, two-digit month, four-digit year separated by hyphens).
- The regex matches digit counts only and does not validate calendar legality (for example, `32-13-2025` would still be swapped).
- `read_file()` opens `B'day.txt` with the system's default text encoding.

---

## Author

**Aditya Gupta**
GitHub: [@adityagupta8136-create](https://github.com/adityagupta8136-create)
