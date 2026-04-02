import tkinter as tk
from tkinter import messagebox

class RailFenceCipher:

    def encrypt(self, text, key):
        rail = [['\n' for i in range(len(text))] for j in range(key)]

        dir_down = False
        row, col = 0, 0

        for i in range(len(text)):
            if row == 0 or row == key - 1:
                dir_down = not dir_down

            rail[row][col] = text[i]
            col += 1

            if dir_down:
                row += 1
            else:
                row -= 1

        result = []
        for i in range(key):
            for j in range(len(text)):
                if rail[i][j] != '\n':
                    result.append(rail[i][j])

        return "".join(result)

    def decrypt(self, cipher, key):
        rail = [['\n' for i in range(len(cipher))] for j in range(key)]

        dir_down = None
        row, col = 0, 0

        for i in range(len(cipher)):
            if row == 0:
                dir_down = True
            if row == key - 1:
                dir_down = False

            rail[row][col] = '*'
            col += 1

            if dir_down:
                row += 1
            else:
                row -= 1

        index = 0
        for i in range(key):
            for j in range(len(cipher)):
                if rail[i][j] == '*' and index < len(cipher):
                    rail[i][j] = cipher[index]
                    index += 1

        result = []
        row, col = 0, 0

        for i in range(len(cipher)):
            if row == 0:
                dir_down = True
            if row == key - 1:
                dir_down = False

            result.append(rail[row][col])
            col += 1

            if dir_down:
                row += 1
            else:
                row -= 1

        return "".join(result)


cipher = RailFenceCipher()

# ===== UI =====
def encrypt_text():
    text = input_text.get("1.0", tk.END).strip()
    key = int(entry_key.get())

    result = cipher.encrypt(text, key)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)

def decrypt_text():
    text = input_text.get("1.0", tk.END).strip()
    key = int(entry_key.get())

    result = cipher.decrypt(text, key)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)


# Window
root = tk.Tk()
root.title("Rail Fence Cipher")
root.geometry("500x400")

# Input
tk.Label(root, text="Input Text:").pack()
input_text = tk.Text(root, height=5)
input_text.pack()

# Key
tk.Label(root, text="Key:").pack()
entry_key = tk.Entry(root)
entry_key.pack()

# Buttons
frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Encrypt", command=encrypt_text, bg="green", fg="white").pack(side=tk.LEFT, padx=10)
tk.Button(frame_btn, text="Decrypt", command=decrypt_text, bg="red", fg="white").pack(side=tk.LEFT, padx=10)

# Output
tk.Label(root, text="Result:").pack()
output_text = tk.Text(root, height=5)
output_text.pack()

root.mainloop()