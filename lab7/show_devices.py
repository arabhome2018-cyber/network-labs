
with open("lab7/devices.csv") as f:
    for line in f:
        if line.startswith("name"):
            continue
        parts = line.strip().split(",")
        name = parts[0]
        ip = parts[1]
        print(name, "->", ip)
