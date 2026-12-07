DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if not (2 <= from_base <= 32 and 2 <= to_base <= 32) or number == "":
        return "ERROR"

    validos: str = DIGITS[:from_base]
    valor: int = 0

    for x in number:
        if x not in  validos:
            return "ERROR"
        valor = valor * from_base + validos.index(x)

    if valor == 0:
        return "ERROR"

    resultado: str = ""
    while valor > 0:
        resultado = DIGITS[valor % to_base] + resultado
        valor //= to_base
    return resultado




print(number_base_converter("1010", 2, 10))
print(number_base_converter("FF", 16, 10))
print(number_base_converter("255", 10, 16))
print(number_base_converter("123", 10, 2))
print(number_base_converter("Z", 36, 10))
print(number_base_converter("35", 10, 36))
print(number_base_converter("123", 1, 10))
print(number_base_converter("G", 16, 10))