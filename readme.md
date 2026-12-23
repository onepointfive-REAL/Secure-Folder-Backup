# Secure Folder Backup

A Python-based utility for encrypting entire folders into `.enc` backup files and restoring them using an encryption key.

## Features

- Encrypt entire folders into secure backup files.
- Restore encrypted backups using an encryption key.
- Automatically copies generated encryption keys to the clipboard.
- Simple Tkinter graphical interface.
- Command-line support through `encrypt.exe` and `decrypt.exe`.
- Run directly from Python or as compiled Windows executables.
- Automated PyInstaller build script.

## Requirements

### Running from Python
- Python 3
- Tkinter
- Cryptography

Install the required dependency:

```bat
py -m pip install cryptography
```

### Running compiled executables
No separate Python installation is required.

## Installation

Download or clone the project and open its folder.

The project should contain:

```text
Secure Folder Backup/
│
├── gui.py
├── encrypt.py
├── decrypt.py
├── icon.ico
└── build.bat
```

Compiled executables will be generated in the `dist` directory.

## Usage

### Graphical Interface

Run `gui.py` or `gui.exe`.

#### Encrypting a Folder

1. Click **Encrypt Folder**.
2. Select the folder you want to encrypt.
3. Choose where to save the `.enc` backup.
4. Wait for encryption to finish.
5. Your encryption key will automatically be copied to your clipboard.
6. Save the key somewhere safe.

**Important:** The encryption script currently deletes the original folder after successful verification. Make sure you have another copy before proceeding.

#### Decrypting a Backup

1. Click **Decrypt Backup**.
2. Select your `.enc` backup file.
3. Enter your encryption key.
4. Choose the destination folder if prompted.
5. Click **Decrypt Backup**.
6. Your files will be restored.

## Command-Line Usage

You can use the encryption and decryption executables without opening the GUI.

### Encrypt a Folder

```bat
encrypt.exe "C:\Users\User\Documents\MyFolder" "C:\Users\User\Desktop\MyFolder.enc"
```

### Decrypt a Backup

```bat
decrypt.exe "C:\Users\User\Desktop\MyFolder.enc" YOUR_ENCRYPTION_KEY "C:\Users\User\Desktop\MyFolder"
```

### Running Directly Through Python

You can also run the scripts without compiling them.

**Encrypt:**

```bat
py encrypt.py "C:\Users\User\Documents\MyFolder" "C:\Users\User\Desktop\MyFolder.enc"
```

**Decrypt:**

```bat
py decrypt.py "C:\Users\User\Desktop\MyFolder.enc" YOUR_ENCRYPTION_KEY "C:\Users\User\Desktop\MyFolder"
```

## Building Executables

The project includes a batch build script that uses PyInstaller.

Run:

```bat
build.bat
```

The build process generates:

- `gui.exe` — Graphical interface.
- `encrypt.exe` — Encryption utility.
- `decrypt.exe` — Decryption utility.

The compiled files are placed in the `dist` directory.

## Important Notes

- Keep your encryption keys safe. Without the correct key, backups cannot be restored.
- Store encryption keys separately from encrypted backups.
- Keep additional copies of important files.
- Test that backups can be successfully decrypted before relying on them.
- Only decrypt backups from trusted sources.
- Do not rely on a backup until you have successfully tested restoring it.

## License

See the repository's license file for usage and distribution terms.
