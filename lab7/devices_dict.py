devices = {}
with open("lab7/devices.csv") as f:
    for line in f: 
        if line.startswith("name"):
            continue
        parts = line.strip().split(",")
        devices[parts[0]] = parts[1]
print(devices)
print(devices["r2"])
