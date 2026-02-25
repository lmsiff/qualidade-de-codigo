def conv(v, t):
    if t == "cf":
        return (v - 32) * 5 / 9
    elif t == "fc":
        return v * 9 / 5 + 32
    elif t == "ck":
        return v + 273.15
    elif t == "kc":
        return v - 273.15
    elif t == "fk":
        return (v - 32) * 5 / 9 + 273.15
    elif t == "kf":
        return (v - 273.15) * 9 / 5 + 32
    else:
        return None


print(conv(100, "cf"))
print(conv(0, "ck"))
