def hex_to_dec(h):
    total = 0
    for ch in h:
        total = total * 16 + "0123456789ABCDEF".index(ch)
    return total
