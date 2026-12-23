
import os
import sys
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def run_script(script, *args):
    name = os.path.splitext(script)[0]

    exe_path = os.path.join(BASE_DIR, name + ".exe")
    py_path = os.path.join(BASE_DIR, script)

    if os.path.isfile(exe_path):
        command = [exe_path, *args]

    elif os.path.isfile(py_path):
        command = [sys.executable, py_path, *args]

    else:
        raise FileNotFoundError(
            f"Could not find {name}.exe or {script}"
        )

    return subprocess.run(
        command,
        capture_output=True,
        text=True,
        cwd=BASE_DIR,
        creationflags=subprocess.CREATE_NO_WINDOW
    )

def encrypt():
    
    initial_dir = BASE_DIR

    if os.path.basename(initial_dir) == "_internal":
        initial_dir = os.path.dirname(initial_dir)

    folder = filedialog.askdirectory(initialdir=initial_dir)

    if not folder:
        return

    output = filedialog.asksaveasfilename(
        initialdir=os.path.dirname(folder),
        initialfile=os.path.basename(folder) + ".enc",
        defaultextension=".enc",
        filetypes=[("Encrypted files", "*.enc")]
    )

    if not output:
        return

    encrypt_button.config(state="disabled", text="Encrypting...")
    root.update()

    try:
        result = run_script("encrypt.py", folder, output)

        if result.returncode != 0:
            messagebox.showerror(
                "Encryption Failed",
                result.stdout + result.stderr
                if result.stdout or result.stderr
                else "Encryption failed. The original folder should remain."
            )
            return

        if not os.path.isfile(output):
            messagebox.showerror(
                "Encryption Failed",
                "The encrypted file was not created."
            )
            return

        if "Key: " not in result.stdout:
            messagebox.showerror(
                "Warning",
                "Backup created, but the encryption key could not be retrieved.\n"
                "Check the script output."
            )
            return

        key = result.stdout.split("Key: ", 1)[1].strip()

        root.clipboard_clear()
        root.clipboard_append(key)
        root.update()

        messagebox.showinfo(
            "Encryption Complete",
            f"Backup saved successfully!\n\n"
            f"File: {output}\n\n"
            "Encryption key copied to clipboard.\n"
            "Save your key somewhere safe!"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        encrypt_button.config(state="normal", text="Encrypt Folder")


def decrypt():
    
    initial_dir = BASE_DIR

    if os.path.basename(initial_dir) == "_internal":
        initial_dir = os.path.dirname(initial_dir)

    file = filedialog.askopenfilename(
        initialdir=initial_dir,
        filetypes=[("Encrypted files", "*.enc")]
    )

    if not file:
        return

    key = key_entry.get().strip()

    if not key:
        messagebox.showwarning(
            "Missing Key",
            "Please enter your encryption key."
        )
        return

    output = os.path.splitext(file)[0]

    if os.path.exists(output):
        if not messagebox.askyesno(
            "Folder Exists",
            f"The folder already exists:\n{output}\n\n"
            "Extraction may overwrite existing files. Continue?"
        ):
            return

    decrypt_button.config(state="disabled", text="Decrypting...")
    root.update()

    try:
        result = run_script("decrypt.py", file, key, output)

        if result.returncode != 0:
            error = result.stderr + result.stdout

            if "InvalidToken" in error or "ValueError" in error:
                messagebox.showerror(
                    "Decryption Failed",
                    "Invalid encryption key or corrupted backup.\n\n"
                    "Check your key and try again."
                )
            elif "BadZipFile" in error:
                messagebox.showerror(
                    "Corrupted Backup",
                    "The decrypted data is not a valid ZIP archive."
                )
            else:
                messagebox.showerror(
                    "Decryption Failed",
                    "Something went wrong:\n\n" + error
                )
            return

        messagebox.showinfo(
            "Decryption Complete",
            f"Backup extracted successfully!\n\n"
            f"Folder: {output}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        decrypt_button.config(state="normal", text="Decrypt Backup")


def toggle_key():
    key_entry.config(
        show="" if show_key.get() else "*"
    )


# Main window
root = tk.Tk()
icon_path = os.path.join(BASE_DIR, "icon.ico")
if os.path.exists(icon_path):
    root.iconbitmap(icon_path)
root.title("Secure Folder Backup")
root.geometry("480x530")
root.resizable(False, False)
root.configure(bg="#171923")

# Colors
BG = "#171923"
PANEL = "#222636"
FG = "#F1F3F9"
MUTED = "#A0A8BC"
BLUE = "#527DDB"
GREEN = "#279B72"

# Header
tk.Label(
    root,
    text="Secure Folder Backup",
    font=("Segoe UI", 21, "bold"),
    bg=BG,
    fg=FG
).pack(pady=(25, 4))

tk.Label(
    root,
    text="Encrypt and restore folders securely",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(pady=(0, 20))


# Encrypt panel
encrypt_panel = tk.Frame(root, bg=PANEL, padx=18, pady=15)
encrypt_panel.pack(fill="x", padx=25, pady=7)

tk.Label(
    encrypt_panel,
    text="ENCRYPT FOLDER",
    font=("Segoe UI", 11, "bold"),
    bg=PANEL,
    fg=FG
).pack(anchor="w")

tk.Label(
    encrypt_panel,
    text="Create an encrypted backup of an entire folder.",
    font=("Segoe UI", 9),
    bg=PANEL,
    fg=MUTED
).pack(anchor="w", pady=(4, 12))

encrypt_button = tk.Button(
    encrypt_panel,
    text="Encrypt Folder",
    command=encrypt,
    font=("Segoe UI", 10, "bold"),
    bg=BLUE,
    fg="white",
    activebackground="#416BC5",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    pady=9
)
encrypt_button.pack(fill="x")


# Decrypt panel
decrypt_panel = tk.Frame(root, bg=PANEL, padx=18, pady=15)
decrypt_panel.pack(fill="x", padx=25, pady=7, ipady=8)

tk.Label(
    decrypt_panel,
    text="DECRYPT BACKUP",
    font=("Segoe UI", 11, "bold"),
    bg=PANEL,
    fg=FG
).pack(anchor="w")

tk.Label(
    decrypt_panel,
    text="Restore a folder using its encryption key.",
    font=("Segoe UI", 9),
    bg=PANEL,
    fg=MUTED
).pack(anchor="w", pady=(4, 10))

key_entry = tk.Entry(
    decrypt_panel,
    font=("Consolas", 10),
    bg="#171923",
    fg=FG,
    insertbackground="white",
    relief="flat",
    show="*"
)
key_entry.pack(fill="x", ipady=8, pady=(0, 8))

show_key = tk.BooleanVar(value=False)

tk.Checkbutton(
    decrypt_panel,
    text="Show encryption key",
    variable=show_key,
    command=toggle_key,
    bg=PANEL,
    fg=MUTED,
    activebackground=PANEL,
    activeforeground=FG,
    selectcolor=BG,
    font=("Segoe UI", 9)
).pack(anchor="w")

decrypt_button = tk.Button(
    decrypt_panel,
    text="Decrypt Backup",
    command=decrypt,
    font=("Segoe UI", 10, "bold"),
    bg=GREEN,
    fg="white",
    activebackground="#20845F",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    pady=9
)
decrypt_button.pack(fill="x", pady=(10, 0))


# Footer
tk.Label(
    root,
    text="SECURE FOLDER BACKUP  •  PYTHON",
    font=("Segoe UI", 8),
    bg=BG,
    fg="#69738A"
).pack(side="bottom", pady=15)


root.mainloop()
