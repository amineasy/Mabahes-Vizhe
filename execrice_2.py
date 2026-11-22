def encrypt(plain_text, key):
    """رمزنگاری سزار: هر حرف به اندازه key جابه‌جا می‌شود."""
    result = ""
    for ch in plain_text:
        if "a" <= ch <= "z":
            result += chr((ord(ch) - ord("a") + key) % 26 + ord("a"))
        elif "A" <= ch <= "Z":
            result += chr((ord(ch) - ord("A") + key) % 26 + ord("A"))
        else:
            result += ch  # فاصله، عدد و علائم بدون تغییر
    return result


def decrypt(cipher_text, key):
    """رمزگشایی سزار: همان جابه‌جایی در جهت عکس."""
    return encrypt(cipher_text, -key)


if __name__ == "__main__":
    text = input("Plain text: ")
    key = int(input("Key: "))

    cipher = encrypt(text, key)
    print("Cipher text:", cipher)
    print("Decrypted  :", decrypt(cipher, key))