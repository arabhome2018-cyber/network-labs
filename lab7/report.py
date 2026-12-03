import os
with open("lab7/devices.csv") as f:
    for line in f:
        if line.startswith("name"):
            continue
        parts = line.strip().split(",")
        name = parts[0]
        print(name, parts[1])
        path = "lab7/" + name + "-routes.txt"
        if os.path.exists(path):
            r = open(path)
            for line2 in r:
                P = line2.split() 
                if len(P) > 2 and P[0].startswith("O") and "/" in P[1]:
                    print(" ", P[1],P[2].strip("[]"))
