def generate_report(domain, data):
    print("\n")
    print("=" * 60)
    print(f"   RECON REPORT FOR: {domain.upper()}")
    print("=" * 60)

    # subdomains
    print(f"\n[SUBDOMAINS] — {len(data['subdomains'])} found")
    print("-" * 60)
    for sub in sorted(data['subdomains']):
        print(f"  → {sub}")

    # IPv4
    print(f"\n[IPv4 ADDRESSES] — {len(data['ipv4'])} found")
    print("-" * 60)
    for ip in sorted(data['ipv4']):
        print(f"  → {ip}")

    # IPv6
    print(f"\n[IPv6 ADDRESSES] — {len(data['ipv6'])} found")
    print("-" * 60)
    for ip in sorted(data['ipv6']):
        print(f"  → {ip}")

    # MX
    print(f"\n[MAIL SERVERS (MX)] — {len(data['mx_records'])} found")
    print("-" * 60)
    for mx in sorted(data['mx_records']):
        print(f"  → {mx}")

    # NS
    print(f"\n[NAME SERVERS (NS)] — {len(data['ns_records'])} found")
    print("-" * 60)
    for ns in sorted(data['ns_records']):
        print(f"  → {ns}")

    # emails
    print(f"\n[EMAILS] — {len(data['emails'])} found")
    print("-" * 60)
    if data['emails']:
        for email in sorted(data['emails']):
            print(f"  → {email}")
    else:
        print("  → none found")

    # people
    print(f"\n[PEOPLE/EMPLOYEES] — {len(data['people'])} found")
    print("-" * 60)
    if data['people']:
        for person in sorted(data['people']):
            print(f"  → {person}")
    else:
        print("  → none found")

    # zone transfer
    print(f"\n[ZONE TRANSFER]")
    print("-" * 60)
    if data['zone_transfer']:
        print("  → SUCCESSFUL! Full DNS map exposed!")
    else:
        print("  → Failed (normal, server is protected)")

    print("\n" + "=" * 60)

    # save to file
    filename = f"{domain}_report.txt"
    with open(filename, "w") as f:
        f.write(f"RECON REPORT FOR: {domain}\n")
        f.write("=" * 60 + "\n\n")

        f.write(f"[SUBDOMAINS] — {len(data['subdomains'])} found\n")
        for sub in sorted(data['subdomains']):
            f.write(f"  → {sub}\n")

        f.write(f"\n[IPv4] — {len(data['ipv4'])} found\n")
        for ip in sorted(data['ipv4']):
            f.write(f"  → {ip}\n")

        f.write(f"\n[IPv6] — {len(data['ipv6'])} found\n")
        for ip in sorted(data['ipv6']):
            f.write(f"  → {ip}\n")

        f.write(f"\n[MX RECORDS] — {len(data['mx_records'])} found\n")
        for mx in sorted(data['mx_records']):
            f.write(f"  → {mx}\n")

        f.write(f"\n[NS RECORDS] — {len(data['ns_records'])} found\n")
        for ns in sorted(data['ns_records']):
            f.write(f"  → {ns}\n")

        f.write(f"\n[EMAILS] — {len(data['emails'])} found\n")
        for email in sorted(data['emails']):
            f.write(f"  → {email}\n")

        f.write(f"\n[PEOPLE] — {len(data['people'])} found\n")
        for person in sorted(data['people']):
            f.write(f"  → {person}\n")

        f.write(f"\n[ZONE TRANSFER]\n")
        if data['zone_transfer']:
            f.write("  → SUCCESSFUL!\n")
        else:
            f.write("  → Failed\n")

    print(f"[+] Report saved to: {filename}")
