from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("NText Editor")
window.geometry("800x500")

# Text area
text_editor = Text(window, wrap="word")
text_editor.grid(row=0, column=1, sticky="nsew")

window.rowconfigure(0, weight=1)
window.columnconfigure(1, weight=1)

def open_file():
    filepath = askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return

    text_editor.delete(1.0, END)

    with open(filepath, "r", encoding="utf-8") as input_file:
        content = input_file.read()
        text_editor.insert(END, content)

    window.title(f"NText Editor - {filepath}")

def save_file():
    filepath = asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return

    with open(filepath, "w", encoding="utf-8") as output_file:
        text = text_editor.get(1.0, END)
        output_file.write(text)

    window.title(f"NText Editor - {filepath}")

# Buttons frame
fr_buttons = Frame(window, relief=RAISED, bd=2)
fr_buttons.grid(row=0, column=0, sticky="ns")

btn_open = Button(fr_buttons, text="Open", command=open_file)
btn_save = Button(fr_buttons, text="Save As", command=save_file)

btn_open.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
btn_save.grid(row=1, column=0, padx=5, pady=5, sticky="ew")

window.mainloop()