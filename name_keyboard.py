"""Name keyboard: my first-year university mini project (student S-15109).

A tiny keyboard with only the letters of my name.
- Click letters (or type them) to spell, then press "reverse" to flip the text.
- Hover the top bar to see my student ID, and the grey bar to see my name.
- Click a colour square to change the text colour; right-click the text box to clear it.

Run: python name_keyboard.py
"""
import tkinter as tk

from name_text import NAME, STUDENT_ID, add, backspace, is_name, name_letters, reverse

COLORS = {"red": "red", "cyan": "cyan", "jasmine purple": "#a23bec", "bright gold": "#fdd017"}
KEYS_PER_ROW = 4


class NameKeyboard:
    def __init__(self, root):
        root.title(NAME)
        root.resizable(False, False)
        self.text = tk.StringVar()

        self._hover_bar(root, STUDENT_ID, "#808000", "#ff00ff")

        self.entry = tk.Entry(root, textvariable=self.text, justify="right", font=("Arial", 14),
                              state="readonly", readonlybackground="white")
        self.entry.pack(fill="x", padx=4, pady=4)
        self.entry.bind("<Button-3>", lambda event: self.clear())

        letters = name_letters()
        for start in range(0, len(letters), KEYS_PER_ROW):
            row = tk.Frame(root)
            row.pack()
            for letter in letters[start:start + KEYS_PER_ROW]:
                tk.Button(row, text=letter, width=4,
                          command=lambda l=letter: self.set(add(self.text.get(), l))).pack(side="left")
        tools = tk.Frame(root)
        tools.pack(pady=2)
        for label, action in (("space", lambda: self.set(add(self.text.get(), " "))),
                              ("⌫", lambda: self.set(backspace(self.text.get()))),
                              ("reverse", lambda: self.set(reverse(self.text.get()))),
                              ("clear", self.clear)):
            tk.Button(tools, text=label, command=action).pack(side="left")

        self.name_bar = self._hover_bar(root, NAME, "#c0c0c0", "#ffa500")

        colours = tk.Frame(root)
        colours.pack(pady=4)
        tk.Label(colours, text="Select the display color: ", bg="pink").pack(side="left")
        for value in COLORS.values():
            swatch = tk.Label(colours, width=6, bg=value, cursor="hand2")
            swatch.pack(side="left", padx=1)
            swatch.bind("<Button-1>", lambda event, v=value: self.entry.config(fg=v))

        root.bind("<Key>", self.on_key)
        root.bind("<BackSpace>", lambda event: self.set(backspace(self.text.get())))

    @staticmethod
    def _hover_bar(root, message, idle, hot):
        bar = tk.Label(root, text="", bg=idle, height=1)
        bar.pack(fill="x")
        bar.bind("<Enter>", lambda event: bar.config(bg=hot, text=message))
        bar.bind("<Leave>", lambda event: bar.config(bg=idle, text=""))
        return bar

    def set(self, value):
        self.text.set(value)
        # little reward: the name bar lights up when the name is spelled right
        if is_name(value):
            self.name_bar.config(bg="#ffa500", text="You spelled it!")

    def clear(self):
        self.text.set("")
        self.entry.config(fg="black")

    def on_key(self, event):
        ch = event.char.upper()
        if ch in name_letters() or ch == " ":
            self.set(add(self.text.get(), ch))


if __name__ == "__main__":
    root = tk.Tk()
    NameKeyboard(root)
    root.mainloop()
