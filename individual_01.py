from string import ascii_lowercase

if __name__ == "__main__":
    universe = set(ascii_lowercase)

    a = set("abfgi")
    b = set("cfgisv")
    c = set("aghi")
    d = set("fwx")

    if not all(s <= universe for s in (a, b, c, d)):
        print("Ошибка: элементы выходят за пределы universe")
        raise SystemExit(1)

    x = (a & b) | c
    y = (a & b) | (c - d)

    print(f"X: {', '.join(sorted(x))}")
    print(f"Y: {', '.join(sorted(y))}")