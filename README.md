# Name keyboard (my first-year university mini project)

A tiny Tkinter keyboard that only has the letters of my name, ABDUL FATHIR.

- Click the letters, or type them, to spell. Use **space**, **⌫** and **clear**.
- Press **reverse** to flip the text backwards.
- Hover the green bar to see my student ID, and the grey bar to see my name.
- Spell the full name and the grey bar says "You spelled it!".
- Click a colour square to change the text colour. Right-click the text box to clear it.

## Run

You only need Python 3 (on Ubuntu also run `sudo apt install python3-tk`).

```bash
python name_keyboard.py
```

## Tests

```bash
python -m unittest discover -s tests
```

## Files

| File | What it is |
| --- | --- |
| `name_keyboard.py` | The window (was `s-15109.py`) |
| `name_text.py` | Typing, backspace and reverse, with no GUI, so it can be tested |
| `tests/` | Unit tests |
