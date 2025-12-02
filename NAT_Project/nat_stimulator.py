
private_ips = [
    "192.168.0.10",  
    "192.168.0.15",  
    "192.168.0.25"   
]

public_ip = "49.207.18.90"

starting_port = 4001

nat_table = {}

current_port = starting_port

for ip in private_ips:
    public_with_port = f"{public_ip}:{current_port}"
    nat_table[ip] = public_with_port
    current_port += 1  

print("\nNAT Translation Table")
print("-" * 40)
print(f"{'Private IP':<18} -> {'Public IP : Port'}")
print("-" * 40)

for private_ip, mapped in nat_table.items():
    print(f"{private_ip:<18} -> {mapped}")

print("\nTotal devices mapped:", len(private_ips))

choice = input("\nDo you want to add a new device? (y/n): ")

if choice.lower() == 'y':
    new_ip = input("Enter new device private IP (e.g., 192.168.0.50): ")
    public_with_port = f"{public_ip}:{current_port}"
    nat_table[new_ip] = public_with_port

    print("\nUpdated NAT Translation Table")
    print("-" * 40)
    print(f"{'Private IP':<18} -> {'Public IP : Port'}")
    print("-" * 40)

    for private_ip, mapped in nat_table.items():
        print(f"{private_ip:<18} -> {mapped}")
