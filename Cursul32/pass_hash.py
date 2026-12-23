import bcrypt


def hash_password(password: str) -> bytes:
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode(), salt)  # Hash password
    return hashed_password

def check_password(entered_password: str, hashed_password: bytes) -> bool:
    if bcrypt.checkpw(entered_password.encode(), hashed_password):
        return True
    else:
        return False

if __name__ == '__main__':
    pw = input("Enter your password: ")

    hashed_pw = hash_password(pw)
    print(hashed_pw)

    print(check_password(pw, hashed_pw))
    print(check_password("worng_pass", hashed_pw))
