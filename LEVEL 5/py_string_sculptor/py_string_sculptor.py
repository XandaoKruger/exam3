def string_sculptor(text: str) -> str:

    res: list = []
    i = 0

    for x in text:
        if x.isalpha():
            res.append(x.upper() if i % 2 else x.lower())
            i += 1
        else:
            res.append(x)
    return "".join(res)


print(string_sculptor("hello"))
print(string_sculptor("Hello World"))
print(string_sculptor("abc123def"))
print(string_sculptor("Python3.9!"))
print(string_sculptor(""))
