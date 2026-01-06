import tkinter as tk

def calculate():
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        result = n1 * n2
        label_result.config(text=f"Result: {result}")
    except:
        label_result.config(text="Please enter valid numbers")

root = tk.Tk()
root.title("Simple Multiplier")
root.geometry("300x200")

label1 = tk.Label(root, text="First number:")
label1.pack(pady=5)

entry1 = tk.Entry(root)
entry1.pack(pady=5)

label2 = tk.Label(root, text="Second number:")
label2.pack(pady=5)

entry2 = tk.Entry(root)
entry2.pack(pady=5)

button = tk.Button(root, text="Multiply", command=calculate)
button.pack(pady=10)

label_result = tk.Label(root, text="")
label_result.pack()

root.mainloop()