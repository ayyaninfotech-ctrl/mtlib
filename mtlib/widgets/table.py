from tkinter import ttk

class Table:
    def __init__(self, root):
        self.tree = ttk.Treeview(root, show="headings")
        self.tree.pack()

    def set_data(self, data):
        self.tree.delete(*self.tree.get_children())

        if len(data) > 0:
            cols = len(data[0])
            self.tree["columns"] = list(range(cols))

            for i in range(cols):
                self.tree.heading(i, text=f"C{i}")

        for row in data:
            self.tree.insert("", "end", values=row)