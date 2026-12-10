import tkinter as tk

class Interface:

    def __init__(self, root: tk.Tk, game) -> None:
        self.root = root
        self.game = game
        self.root.title('Wordle')
        self.word_lenght = 5
        self.tries = 5

        self.build_game()
        self.rows[0][0].focus_set()
        print("Loaded interface")

    def build_game(self) -> None:
        self.rows = []
        for i in range(self.tries):
            row = []
            for col in range(self.word_lenght):
                entry = tk.Entry(self.root, width=3, font=("Arial", 14), bd=0.05, highlightbackground="gray", justify="center")
                entry.grid(row=i, column=col, pady=3, padx=1)
                entry.bind('<Return>', self.on_enter)
                entry.bind('<KeyRelease>', self.on_letter)
                row.append(entry)
            self.rows.append(row)

    def on_enter(self, event=None) -> None:
        if event is None:
            return
        elif event.widget.grid_info()['column'] == self.word_lenght - 1:
            print("Pressed enter")
            row = event.widget.grid_info()['row']
            current_attempt = "".join(entry.get() for entry in self.rows[row])
            print(current_attempt)
            self.game.check(current_attempt.strip().lower())
        else:
            return

    def on_letter(self, event=None) -> None:
        if event is None:
            return
        elif not event.char.isalpha():
            return
        elif event.widget.grid_info()['column'] != self.word_lenght -1:
            print('Letter pressed')
            target_row = event.widget.grid_info()['row']
            target_column = event.widget.grid_info()['column'] + 1
            self.rows[target_row][target_column].focus_set()
        else:
            return