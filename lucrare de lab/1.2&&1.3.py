def get_alphabet():
    return list("CRYPTOGAHBDEFIJKMNQSUVWXZ")

def caesar_two_keys(text, k1, k2, mode):
    alphabet = get_alphabet()
    n = 26
    text, k2 = text.upper().replace(" ", ""), k2.upper()

    if not (0 <= k1 <= 26): raise ValueError("Key1 1–25")
    if len(k2) < 7 or not all(c in alphabet for c in k2): raise ValueError("Key2 ≥7 letters")
    if not all(c in alphabet for c in text): raise ValueError("Text A–Z only")

    res = ""
    for i, ch in enumerate(text):
        x = alphabet.index(ch)
        s = alphabet.index(k2[i % len(k2)])
        y = (x + k1 + s) % n if mode == "e" else (x - k1 - s) % n
        res += alphabet[y]
    return res

if __name__ == "__main__":
    m = input("(e/d): ").lower()
    k1 = int(input("k1: "))
    k2 = input("k2: ")
    t = input("text: ")
    try: print("=>", caesar_two_keys(t, k1, k2, m))
    except ValueError as e: print("Error:", e)