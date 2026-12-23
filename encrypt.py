
import sys, os, zipfile, shutil, io
from cryptography.fernet import Fernet

folder, output = sys.argv[1:3]
key = Fernet.generate_key()
cipher = Fernet(key)

try:
    with zipfile.ZipFile("temp.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(folder):
            for file in files:
                path = os.path.join(root, file)
                z.write(path, os.path.relpath(path, folder))

    with open("temp.zip", "rb") as f:
        encrypted = cipher.encrypt(f.read())

    with open(output, "wb") as f:
        f.write(encrypted)

    # Verify encrypted file
    with open(output, "rb") as f:
        decrypted = cipher.decrypt(f.read())

    with zipfile.ZipFile(io.BytesIO(decrypted)) as z:
        if z.testzip() is not None:
            raise Exception("ZIP verification failed!")

    os.remove("temp.zip")

    # Delete original only after successful verification
    shutil.rmtree(folder)

    print("Encrypted:", output)
    print("Verification: SUCCESS")
    print("Key:", key.decode())

except Exception as e:
    if os.path.exists("temp.zip"):
        os.remove("temp.zip")

    print("ERROR:", e)
    print("Original folder preserved.")
    sys.exit(1)
