from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

class Axes:
    def __init__(self, root):
        self.fig, self.ax = plt.subplots(figsize=(4,4))
        self.ax.axis('off')

        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().pack()

    def imshow(self, img):
        if isinstance(img, str):
            img = Image.open(img)

        self.ax.clear()
        self.ax.imshow(img)
        self.ax.axis('off')
        self.canvas.draw()