import base64

# ─── Morse Code Dictionary ────────────────────────────────────────────────────

MORSE_CODE = {
    'A': '.-',   'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..', '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '/': ' '
}

KEYWORD = "placeholder"  # example keyword for reverse cipher

# ─── Base64 → Morse ───────────────────────────────────────────────────────────

def base64_to_morse(encoded: str) -> str:
    return base64.b64decode(encoded.encode('utf-8')).decode('utf-8')

# ─── Morse → Text ─────────────────────────────────────────────────────────────

def morse_to_text(morse: str) -> str:
    return ''.join(MORSE_CODE.get(code, '?') for code in morse.split(' '))

# ─── KEYWORD Reverse Cipher ─────────────────────────────────────────────

def keyword_decrypt(text: str) -> str:
    result = []
    ki = 0
    for ch in text.upper():
        if ch.isalpha():
            shift = ord(KEYWORD[ki % len(KEYWORD)]) - ord('A')
            decrypted = chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
            result.append(decrypted)
            ki += 1
        else:
            result.append(ch)
    return ''.join(result)

# ─── DECRYPT: Base64 → Morse → keyword reverse → Plain text ─────────────────────

def decrypt(encoded: str) -> str:
    morse  = base64_to_morse(encoded)
    ciphered = morse_to_text(morse)
    text   = keyword_decrypt(ciphered)
    return text

# ─── Example Usage ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    encoded = "placeholder"

    result = decrypt(encoded)
    print(f"Encrypted : {encoded}")
    print(f"Decrypted : {result}")