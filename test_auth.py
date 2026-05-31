from config.auth import hash_password
from config.auth import verify_password

password = "123456"

hashed = hash_password(password)

print("HASHED:")
print(hashed)

print(
    verify_password(
        "123456",
        hashed
    )
)