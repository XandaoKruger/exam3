from rich import print

def echo_validator(text: str) -> bool:
    s = "".join(x.lower() for x in text if x.isalpha())
    if not s:
        return False
    return s == s[::-1]

print(echo_validator("racecar"))
print(echo_validator("A man a plan a canal Panama"))
print(echo_validator("race a car"))
print(echo_validator("Was it a car or a cat I saw"))
print(echo_validator("hello"))
print(echo_validator("Madam Im Adam"))
print(echo_validator("Madam"))
print(echo_validator("Able was I ere I saw Elba"))
print(echo_validator("abbza"))
print(echo_validator(""))
print(echo_validator("A man, a plan, a canal Panama"))
