import tkinter as tk
import ui
import words as w
import game as g

def main() -> None:
    loading = w.Words()
    w.Words.load(loading)

    game = g.Game(loading)

    root = tk.Tk()
    ui.Interface(root, game)
    root.mainloop()

if __name__ == "__main__":
    main()