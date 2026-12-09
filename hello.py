# Простая программа: перевод температуры из Цельсия в Фаренгейт
def to_fahrenheit(c):
    return c * 9 / 5 + 32

for c in (-10, 0, 20, 36.6):
    print(f"{c} °C = {to_fahrenheit(c):.1f} °F")
