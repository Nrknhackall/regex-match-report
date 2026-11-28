# Regex Match Report

Run a Python regular expression against a UTF-8 text file and report every match as JSON, including character offsets, one-based line/column positions, and capture group values and spans. Input is never modified.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py regex_match_report.py "(?P<key>\w+)=(\d+)" settings.txt
Get-Content settings.txt -Raw | py regex_match_report.py "(?P<key>\w+)=(\d+)" -
py regex_match_report.py "^error" app.log --ignore-case --multiline
```

The regular expression uses Python's `re` syntax. Positions count Unicode code points, with one-based line and column numbers. Invalid patterns and unreadable files return exit code `2`.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```
