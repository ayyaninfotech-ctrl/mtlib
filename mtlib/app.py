import tkinter as tk
from .widgets.axes import Axes
from .widgets.button import Button
from .widgets.table import Table

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MTLIB GUI")

    def axes(self, name):
        return Axes(self.root)

    def button(self, text, command):
        return Button(self.root, text, command)

    def table(self, name):
        return Table(self.root)

    def run(self):
        self.root.mainloop()