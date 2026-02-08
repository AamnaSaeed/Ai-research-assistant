
import tkinter as tk
from app.gui import SemanticSearchGUI

def main():
    root = tk.Tk()
    root.geometry("900x700")
    app = SemanticSearchGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
