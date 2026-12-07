def key(s: str) -> tuple:
    vowels: str = "aeiou"
    criteria: tuple = (len(s), s.lower(), sum(x in vowels for x in s.lower()))
    return criteria

def cryptic_sorter(strings: list[str]) -> list[str]:
    copy: str = strings.copy()

    for i in range(1, len(copy)):
        now_pos = copy[i]
        key_pos = key(now_pos)

        j = i - 1

        while j >= 0 and key(copy[j]) > key_pos:
            copy[j + 1] = copy[j]
            j -= 1

        copy[j + 1] = now_pos

    return copy

print(cryptic_sorter(["aaAAbbBB", "testando", "TestAndo", "cachorro", "dOg", "DoGUInho"]))
