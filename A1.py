from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

root=Tk()
root.geometry("600x500")
root.title("Text Editor")
root.rowconfigure(0,minsize=800, weight=1)
root.columnconfigure(1, minsize=800, weight=1)

def open_file():
    file_path = askopenfilename(filetypes=  [("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return
    text_edit.delete(1.0, END)
    with open(file_path,"r") as input_file:
        text = input_file.read()
        text_edit.insert(END, text)
        input_file.close()
    root.title(f"Text Editor - {file_path}")
    
def save_file():
    file_path = asksaveasfilename(defaultextension="txt", filetypes=  [("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return
    with open(file_path,"w") as output_file:
        text = text_edit.get(1.0, END)
        output_file.write(text)
        output_file.close()
    root.title(f"Text Editor - {file_path}")

text_edit = Text(root)
fr_buttons = Frame(root, relief=RAISED, bd=2)
btn_open=Button(fr_buttons, text="Open", command=open_file)
btn_save=Button(fr_buttons, text="Save As...", command=save_file)
btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=1, column=0, sticky="ew", padx=5,pady=5)
fr_buttons.grid(row=0, column=0, sticky="ns")
text_edit.grid(row=0, column=1, sticky="nsew")

root.mainloop()