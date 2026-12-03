with open("lab7/r1-routes.txt") as f:
    for line in f:
        parts = line.split()
        if len(parts) < 3:
            continue
        if not parts [0].startswith("O"):
            continue
        if "/" not in parts[1]:
            continue
        prefix = parts[1]
        metric = parts[2].strip("[]")
        if "via" in parts:
            i = parts.index("via")
            nexthop = parts[i + 1].rstrip(",")
            print(prefix, metric, "via", nexthop)
        else:
            print(prefix, metric, "directly connected")
