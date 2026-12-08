def whisper_cipher(text: str, shift: int) -> str:

    res: str = ""

    for x in text:
        if x.isalpha():
            base = ord("A") if x.isupper() else ord("a")
            res += chr((ord(x) - base + shift) % 26 + base)
        else:
            res += x
    return res


print(whisper_cipher("hello", 3))
print(whisper_cipher("Hello World!", 1))
print(whisper_cipher("xyz", 3))
print(whisper_cipher("ABC123def", 5))
print(whisper_cipher("", 10))
print(whisper_cipher("abc", -3))