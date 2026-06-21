def merge_results(host, dig, sublist3r, harvester, dnsrecon):
    print("\n[*] Merging all results...")

    merged = {
        'subdomains': set(),
        'ipv4': set(),
        'ipv6': set(),
        'mx_records': set(),
        'ns_records': set(),
        'emails': set(),
        'people': set(),
        'zone_transfer': False
    }

    # subdomains from all tools
    merged['subdomains'].update(host)
    merged['subdomains'].update(dig.get('subdomains', set()))
    merged['subdomains'].update(sublist3r)
    merged['subdomains'].update(harvester.get('subdomains', set()))
    merged['subdomains'].update(dnsrecon.get('subdomains', set()))

    # IPs
    merged['ipv4'].update(dig.get('ipv4', set()))
    merged['ipv4'].update(harvester.get('ips', set()))
    merged['ipv4'].update(dnsrecon.get('ipv4', set()))

    # IPv6
    merged['ipv6'].update(dig.get('ipv6', set()))
    merged['ipv6'].update(dnsrecon.get('ipv6', set()))

    # MX records
    merged['mx_records'].update(dig.get('mx_records', set()))
    merged['mx_records'].update(dnsrecon.get('mx_records', set()))

    # NS records
    merged['ns_records'].update(dig.get('ns_records', set()))
    merged['ns_records'].update(dnsrecon.get('ns_records', set()))

    # emails and people (harvester only)
    merged['emails'].update(harvester.get('emails', set()))
    merged['people'].update(harvester.get('people', set()))

    # zone transfer
    merged['zone_transfer'] = dnsrecon.get('zone_transfer', False)

    # clean subdomains
    cleaned = set()
    for sub in merged['subdomains']:
        sub = sub.strip()
        if sub.startswith("2F"):
            continue
        if sub.startswith("Encrypted"):
            continue
        if " " in sub:
            continue
        cleaned.add(sub)
    merged['subdomains'] = cleaned

    print(f"[+] Merge complete:")
    print(f"    subdomains : {len(merged['subdomains'])}")
    print(f"    ipv4       : {len(merged['ipv4'])}")
    print(f"    ipv6       : {len(merged['ipv6'])}")
    print(f"    mx records : {len(merged['mx_records'])}")
    print(f"    ns records : {len(merged['ns_records'])}")
    print(f"    emails     : {len(merged['emails'])}")
    print(f"    people     : {len(merged['people'])}")

    return merged
