import subprocess
routers = ["r1", "r2", "r3"]
for r in routers:
    result = subprocess.run(
["sudo", "docker", "exec", "clab-lab5-" + r, "vtysh", "-c", "show ip ospf neighbor"], capture_output = True, text = True)
    full_count = result.stdout.count("Full")
    print(r + ":" + str(full_count) + "neighbor Full")
    for line in result.stdout.splitlines():
        if "Full" in line:
            print(line.split()[0])
