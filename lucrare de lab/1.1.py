def get_alphabet():
    return list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def caesar_cipher(text, key, mode):
    alphabet = get_alphabet()
    n = len(alphabet)
    text = text.upper().replace(" ", "")

    if not all(ch in alphabet for ch in text):
        raise ValueError("A–Z.")

    if not (1 <= key <= 25):
        raise ValueError("1-2")

    result = ""
    for ch in text:
        x = alphabet.index(ch)
        if mode == "e":
            y = (x + key) % n
        elif mode == "d":
            y = (x - key) % n
        else:
            raise ValueError("E SAU D")
        result += alphabet[y]

    return result

if __name__ == "__main__":
    print("Caesar Cipher")
    mode = input("(e = encrypt, d = decrypt): ").lower()
    key_input = input(" (1-25): ")

    if not key_input.isdigit():
        print("Error: Intre 1-25")
    else:
        key = int(key_input)
        text = input("Text:")
        try:
            result = caesar_cipher(text, key, mode)
            print("Result:", result)
        except ValueError as e:
            print("Error:", e)
