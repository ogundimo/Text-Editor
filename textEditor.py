import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename

filename = None

def get_filename(filepath):
    tokens = filepath.split("/")
    return tokens[len(tokens) - 1]

def open_file(window, text_edit):
    filepath = askopenfilename(filetypes=[("Text Files", "*.txt")])

    if not filepath:
        return
    
    filename = get_filename(filepath=filepath)
    text_edit.delete(1.0, tk.END)
    with open(filepath, "r") as f:
        content = f.read()
        text_edit.insert(tk.END, content)
    window.title(f"{filename}")

def save_file(window, text_edit):
    filepath = asksaveasfilename(filetypes=[("Text Files", "*.txt")])
    
    if not filepath:
        return 
    
    filename = get_filename(filepath=filepath)
    with open(filepath, "w") as f:
        content = text_edit.get(1.0, tk.END)
        f.write(content)
    window.title(f"{filename}")


def main():
    root = tk.Tk()
    root.title("Text Editor")

    #set the size of the window
    root.rowconfigure(0, minsize=400)
    root.columnconfigure(1, minsize=500)

    text_edit = tk.Text(root, font="Helvetica 18")
    text_edit.grid(row=0, column=1)

    frame = tk.Frame(root, relief=tk.RAISED, bd=2)
    save_button = tk.Button(frame, text = "SAVE", command=lambda: save_file(root, text_edit))
    open_button = tk.Button(frame, text = "OPEN",command=lambda: open_file(root, text_edit))

    save_button.grid(row=0,column=0, padx =5, pady=5, sticky="ew")
    open_button.grid(row=1,column=0, padx=5, sticky="ew")

    frame.grid(row=0,column=0, sticky='ns')

    root.bind("<Control-s>", lambda x: save_file(root, text_edit))
    root.bind("<Control-o>", lambda x: open_file(root, text_edit))
    root.mainloop()


if __name__ == "__main__":
    main()