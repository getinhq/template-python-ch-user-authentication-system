import bcrypt

def hash_password(password: str) -> bytes:
    raise NotImplementedError

def verify_password(password: str, hashed: bytes) -> bool:
    raise NotImplementedError
