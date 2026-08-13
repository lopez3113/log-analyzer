# FEEDBACK

## `README.md`
1. `.md` files have two views: `raw` and `rendered`. The `raw` view is the one you "code", while the `rendered` view is the one you visualize in a PDF-style format. In your `README.md`, you are incorrectly escaping the tokens `#` (headers), `*` (items), and `_` (e.g. `__init__.py`). That's why the rendered view is not working properly on GitHub.
2. I don't know what your purpose is in using `&#x20;`, but this is incorrect.
3. The table in the `How It Works` section is not rendering because you have line breaks between rows.
4. In the `Project Structure` section, explain in your own words the purpose of each file.

## `scr/parser.py`
The regex properly captures the required fields; nonetheless, it can be improved.
1. By no means can you start a regex with a capturing group. You must delimit the regex. In this case, with `(?<=\n)`. If needed, feel free to add a line break at the beginning of `raw/logs.txt`.
2. `((?:\d{1,4}(?:-\d{2})+))` contains an unnecessary non-capturing group. Besides, `\d{1,4}` is incorrect; we should require exactly four digits. Finally, using `+` in `(?:-\d{2})+` is incorrect, as it captures `2026-12-12-12-12-12`.
3. `[\ ]` means that you must have one of the elements of the set. In this case, it is a set with a single element: whitespace. Thus, the set is unnecessary, as is escaping the whitespace.
4. `(?:\d{1,2}(?::\d{2})+))` contains an unnecessary non-capturing group. Besides, using `+` in `(?::\d{2})+` is incorrect, as it captures `12:12:12:12:12:12`.

Proposed regex: `(?<=\n)(\d{4}\-\d{2}\-\d{2}) (\d{1,2}:\d{2}:\d{2}) (INFO|WARNING|ERROR) ([a-z ]+)(?=\n)`

## `scr/main.py`
It is bad practice not to include an `if __name__ == "__main__":` block to encapsulate the commands you want to run when calling the file.

## Correct Files
- `requirements.txt`
- `.gitignore`
- `src/__init__`
- `data/*` (`*` indicates all files inside the `data` folder)