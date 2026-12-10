def parse(filenames):
    runs, t = [], None
    for line in open(filenames, errors="ignore"):
        word = line.lstrip("> ").split()
        if len(word) > 5 and word[0] == "ST":
            t = word[5]
        elif len(word) >= 6 and word[0] == "DS":
            try:
                counts = [hex_to_dec(w) for w in word[1:6]]
            except ValueError:
                continue
            runs.append((t, counts))
    return runs
