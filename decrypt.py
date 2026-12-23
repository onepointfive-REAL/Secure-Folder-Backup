import sys, zipfile, io
from cryptography.fernet import Fernet

file, key, output = sys.argv[1:4]

with open(file, "rb") as f:
    data = Fernet(key.encode()).decrypt(f.read())

with zipfile.ZipFile(io.BytesIO(data)) as z:
    z.extractall(output)

print("Extracted to:", output)